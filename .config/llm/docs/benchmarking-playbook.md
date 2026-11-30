# Benchmarking Playbook: Throughput, TTFT, and Cache Hit Latency

## 1. Objectives

This playbook defines reproducible procedures for measuring:
1. **Prefill Throughput**: Prompt evaluation processing speed in tokens per second (`prompt_eval_tokens / prompt_eval_ms * 1000`).
2. **Autoregressive Decode Throughput**: Generation speed in tokens per second (`eval_tokens / eval_ms * 1000`).
3. **Time-To-First-Token (TTFT)**: Total latency in milliseconds between dispatching a prompt and receiving token 1.
4. **KV Cache Head Swapping**: Latency delta between a cold prefill turn vs. an opportunistic warm-head swap (`< 5 ms`).

---

## 2. Test Environment Setup

1. **Verify Engine Health**:
   Ensure Lemonade is serving on `http://127.0.0.1:13305`:
   ```powershell
   curl.exe -s http://127.0.0.1:13305/api/v1/models
   ```
2. **Verify Mutual Exclusion**:
   Run the process safety guardrail:
   ```powershell
   python "$HOME\.config\lemonade\check_processes.py"
   ```
3. **Set Shell Environment**:
   ```powershell
   . "$HOME\.config\llm\shell\llm_env.ps1"
   ```

---

## 3. Automated Benchmark Procedures

### A. Throughput Sweep (`benchmark_throughput.py`)
Runs automated prompt evaluation sweeps across standard context lengths: 256, 1,024, 4,096, 16,384, 32,768, and 65,536 tokens.

```powershell
python "$HOME\.config\llm\scripts\benchmark_throughput.py" --model "Qwen3.8-35B-A3B-Distill-GGUF-Q5_K_M" --lengths 1024 4096 16384 32768
```

**Key Metrics Captured**:
- `Prompt Tokens`: Exact prompt size evaluated.
- `Prefill Tok/s`: Rate at which prompt context is absorbed into KV cache.
- `Decode Tok/s`: Token generation rate.
- `Memory Bandwidth Saturation`: Empirical drop in decode tok/s as context length approaches 64K–256K.

### B. KV Cache Latency & TTFT Sweep (`benchmark_cache_latency.py`)
Evaluates the latency savings of local KV cache reuse:
1. **Cold Run (0% Cache)**: Dispatches a synthetic 8K token context with unique prefix $\rightarrow$ records TTFT.
2. **Warm Run (100% Prefix Hit)**: Dispatches the identical 8K token context $\rightarrow$ records TTFT.
3. **Post-Tool-Mask Run**: Dispatches context with masked tool responses $\rightarrow$ verifies prefix reuse up to the masked index.

```powershell
python "$HOME\.config\llm\scripts\benchmark_cache_latency.py" --model "Qwen3.8-35B-A3B-Distill-GGUF-Q5_K_M"
```

**Expected Results on Strix Halo**:
- **Cold TTFT (8K Context)**: ~2,800 ms – 4,500 ms.
- **Warm Prefix TTFT (8K Cached)**: **< 15 ms** (representing > 99.5% latency reduction).
- **Opportunistic Warm-Swap TTFT**: **< 5 ms**.

### C. Aider Code-Editing Benchmark (`run_aider_bench.py`)
Evaluates model editing fidelity and self-healing:
1. Tests whole vs. diff editing formats on `Qwen3-Coder-30B` and `Qwen3.8-35B`.
2. Verifies that `--auto-test` successfully feeds tracebacks to the model and resolves syntax errors in $\le 2$ iterations.
