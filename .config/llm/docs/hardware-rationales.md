# Hardware & Architectural Rationales: AMD Ryzen AI MAX+ 395 (Strix Halo)

## 1. System Architecture Overview

The AMD Ryzen AI MAX+ 395 ("Strix Halo") is a heterogeneous System-on-Chip (SoC) designed with unified memory architecture:
- **CPU**: 16 Zen 5 cores (32 threads).
- **iGPU**: 40 Compute Units (RDNA 3.5, Radeon 8060S).
- **NPU**: XDNA 2 architecture delivering 50+ TOPS INT8.
- **Unified Memory Subsystem**: 128 GB LPDDR5X-8000 operating on a 256-bit bus, providing an aggregate peak memory bandwidth of ~256 GB/s.

Because memory is shared dynamically across CPU, GPU, and NPU without physical PCIe traversal bottlenecks, large language models (LLMs) with high parameter counts (e.g. 30B–35B) can execute fully in unified VRAM. However, memory bus bandwidth is the critical performance bottleneck during autoregressive decoding.

---

## 2. Model Allocations & Context Sizing Constraints

### A. Architect / Planner: `Qwen3.8-35B-A3B-Distill-GGUF-Q5_K_M`
- **Context Size**: **262,144 tokens (256K)**.
- **Engine / Device**: GPU via ROCm (`llama-server.exe`).
- **Tuned Arguments**:
  ```text
  --parallel 2 --kv-unified --cache-ram 16384 --batch-size 4096 --ubatch-size 1024 --flash-attn on --cache-type-k q8_0 --cache-type-v q8_0
  ```
- **Rationale**:
  1. **Dual-Slot Architecture (`--parallel 2`)**: Slot 0 serves the live interactive session (Goose, Aider, or Antigravity), while Slot 1 serves speculative background operations, specifically asynchronous compaction head prefilling.
  2. **Unified KV Cache with RAM Tiering (`--kv-unified --cache-ram 16384`)**: Utilizing 16 GB of system RAM as an extended staging tier prevents VRAM eviction while maintaining 256K headroom.
  3. **Flash Attention (`--flash-attn on`)**: Reduces quadratic memory scaling for attention matrices, allowing 256K sequences to process within acceptable compute envelopes.
  4. **Quantized KV Cache (`q8_0`)**: Reduces KV cache memory footprint by 50% relative to FP16 with negligible perplexity degradation (< 0.05 PPL increase).

### B. Coder: `Qwen3-Coder-30B-A3B-Instruct-GGUF`
- **Context Size**: **131,072 tokens (128K)** (Strict).
- **Engine / Device**: GPU via ROCm (`llama-server.exe`).
- **Tuned Arguments**:
  ```text
  --parallel 1 --flash-attn on --batch-size 2048 --ubatch-size 512
  ```
- **Critical Constraint**:
  - Setting `ctx_size: 262144` with default `--parallel 4` requires allocating 4 KV cache slots of 256K tokens each.
  - At FP16 or Q8, 4 slots of 256K context require over 80 GB of KV cache memory alone on top of the ~24 GB model weights, triggering an out-of-memory allocation failure:
    ```text
    llama_kv_cache_init: failed to allocate memory for KV cache
    llama-server.exe: exit code 1
    ```
  - Locking `--parallel 1` and `ctx_size: 131072` ensures stable, repeatable startup with maximum decode throughput.

### C. Fast Scout: `gemma-4-12B-it-qat`
- **Context Size**: **131,072 tokens (128K)**.
- **Engine / Device**: GPU via ROCm (`llama-server.exe`).
- **Tuned Arguments**: `--parallel 1 --flash-attn on`.
- **Role**: Fast file discovery, structural code search, and high-speed symbol triage prior to delegating to 30B/35B models.

### D. NPU Offload: `qwen3.8-mtp-27b-FLM`
- **Context Size**: **8,192 tokens (8K)**.
- **Engine / Device**: XDNA 2 NPU + CPU (`flm.exe`).
- **Role**: Zero-GPU background code generation and diff editing.

---

## 3. Co-Residency & Process Guardrails

### The GPU / NPU Mutual Exclusion Rule
- **Phenomenon**: Attempting to execute `llama-server.exe` (ROCm driver accessing the iGPU) and `flm.exe` (AMD Ryzen AI software stack accessing the NPU) concurrently can result in memory bus lockups, kernel panics, or driver resets.
- **Operational Enforcement**:
  - The script `check_processes.py` checks the system process table.
  - If `flm.exe` is running, `llama-server.exe` must not be spawned until `flm.exe` terminates, and vice versa.
  - Automated tasks in `setup_lemonade_options.py` and benchmark runners invoke `check_processes.py` as an assertion prior to initiating heavy inference runs.
