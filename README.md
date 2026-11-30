# LLM & Agent Dotfiles (`llm-dotfiles`)

Declarative configuration repository for local Large Language Model (LLM) runtimes, autonomous agent frameworks ([Goose](https://github.com/block/goose), [Aider](https://github.com/paul-gauthier/aider)), hardware-specific performance tuning rationales, and automated benchmarking playbooks.

Optimized specifically for the **AMD Ryzen AI MAX+ 395 ("Strix Halo")** unified memory architecture (128 GB LPDDR5X-8000 shared memory).

Managed via [`vcsh`](https://github.com/RichiH/vcsh) as a modular topic dotfile repository rooted under `~/.config/`, with a standalone mirror at `~/src/llm-dotfiles`.

---

## 1. Repository Layout

```text
llm-dotfiles/
├── README.md                                 # This file: comprehensive documentation & deployment guide
├── .config/
│   ├── lemonade/
│   │   ├── recipe_options.json.template      # Tuned context sizes, slot allocations, and ROCm batch options
│   │   ├── setup_lemonade_options.py         # Bi-directional sync tool between recipe_options.json & user_models.json
│   │   └── check_processes.py                # Mutual exclusion guardrail (llama-server.exe vs flm.exe)
│   ├── goose/
│   │   ├── config.yaml.example               # Full Goose agent profile (fast compact, in-band, editor: vim)
│   │   ├── recipes/
│   │   │   ├── architect.yaml                # 256K planning recipe with proactive compaction threshold (0.55)
│   │   │   └── coder.yaml                    # 128K focused implementation recipe
│   │   └── hints/
│   │       └── AGENTS.md.template            # Context hint template for agentic project workspaces
│   ├── aider/
│   │   ├── .aider.conf.yml.example           # Aider Lemonade connection settings and vim editor binding
│   │   ├── .aider.model.settings.yml         # Model edit format mappings (whole vs diff)
│   │   ├── model_metadata.json               # Zero-cost local metadata and context token limits
│   │   └── POWERSHELL_GUIDE.md               # PowerShell command execution reference loaded via read: [...]
│   └── llm/
│       ├── README.md                         # Internal package overview
│       ├── docs/
│       │   ├── hardware-rationales.md        # Detailed Strix Halo unified memory analysis
│       │   ├── compaction-architecture.md    # Tier-0, token-0 cache preservation, and warm-head swapping
│       │   ├── benchmarking-playbook.md      # Empirical testing methodology for tok/s, TTFT, and cache reuse
│       │   ├── pinned-models.md              # Pinned GGUF models, commit SHAs, security audits & Lemonade pinning
│       │   └── powershell-execution-guardrails.md # First-try command execution rules & empirical failure taxonomy
│       ├── templates/
│       │   ├── README.md                     # Chat template catalog, override guide, and customization recipes
│       │   └── *.jinja                       # 15 extracted, pristine Jinja2 chat templates for drop-in overrides
│       ├── scripts/
│       │   ├── benchmark_throughput.py       # Automated prefill and generation tok/s benchmark
│       │   ├── benchmark_cache_latency.py    # Cold vs warm-swapped TTFT cache hit evaluation
│       │   └── run_aider_bench.py            # Automated test-driven code editing evaluation
│       └── shell/
│           ├── llm_env.ps1                   # PowerShell environment loader (EDITOR=vim, Goose env vars)
│           ├── llm_env.sh                    # POSIX/Bash equivalent loader
│           └── vcsh.ps1                      # PowerShell helper for vcsh repository management
```

---

## 2. Hardware Architecture & Tuning Rationales

### Platform Profile: AMD Ryzen AI MAX+ 395 ("Strix Halo")
- **CPU**: 16 Zen 5 cores (32 threads).
- **iGPU**: 40 Compute Units (RDNA 3.5, Radeon 8060S).
- **NPU**: XDNA 2 architecture delivering 50+ TOPS INT8.
- **Unified Memory Subsystem**: 128 GB LPDDR5X-8000 operating on a 256-bit bus, providing ~256 GB/s aggregate bandwidth.

Because memory is shared dynamically across CPU, GPU, and NPU without PCIe bus traversal overhead, models with 30B–35B parameters can execute entirely in unified VRAM. However, **memory bandwidth** is the primary performance bottleneck during autoregressive decoding.

---

### Per-Model Allocations & Constraints

| Model Identifier | Engine / Device | Target Context Size | Slots (`--parallel`) | Tuned Parameters & Rationale |
| :--- | :--- | :--- | :--- | :--- |
| **`Qwen3.8-35B-A3B-Distill-GGUF-Q5_K_M`** | GPU (ROCm) | **262,144 (256K)** | 2 | `--kv-unified --cache-ram 16384 --batch-size 4096 --ubatch-size 1024 --flash-attn on --cache-type-k q8_0 --cache-type-v q8_0`. Slot 0 serves active user session; Slot 1 serves speculative compaction head prefill without VRAM exhaustion. |
| **`Qwen3-Coder-30B-A3B-Instruct-GGUF`** | GPU (ROCm) | **131,072 (128K)** | 1 (Strict) | **Hard constraint**: Setting context to 256K with default 4 slots crashes `llama-server.exe` (exit code 1) due to OOM allocating 4 KV cache slots. Must run with `--parallel 1`. |
| **`zai-org_GLM-4.7-Flash-GGUF-Q6_K`** | GPU (ROCm) | **202,752 (202K)** | 1 | Configured to maximum stable architectural context limit. |
| **`gemma-4-12B-it-qat`** | GPU (ROCm) | **131,072 (128K)** | 1 | Fast scout model optimized for rapid file search and repo scanning. |
| **`qwen3.8-mtp-27b-FLM`** | NPU (XDNA 2) + CPU | **8,192 (8K)** | 1 | Zero GPU utilization background coder; requires strict 8K context and diff edit format. |

---

### Process Mutual Exclusion Guardrail
- **Conflict**: Concurrently running `llama-server.exe` (ROCm GPU driver) and `flm.exe` (XDNA 2 NPU driver) causes memory bus contention and driver lockups.
- **Enforcement**: Run `.config/lemonade/check_processes.py` before executing heavy workloads to verify mutual exclusion.

---

## 3. Compaction Architecture & KV Cache Lifecycle

### The Local LLM KV Cache Problem
Unlike cloud APIs with remote prompt caching across distributed clusters, local inference on **llama.cpp / Lemonade** relies on exact prefix matching in GPU memory:
1. **Token-0 Sensitivity**: Prompts are evaluated left-to-right. Modifying or stripping token 0 (the system prompt or initial tool definitions) **invalidates 100% of the downstream KV cache**.
2. **Prefill Latency Penalty**: A 64K context prefill on a local APU takes 15–30 seconds. Invalidate the cache, and every conversational turn incurs this latency penalty.

### Multi-Tier Solution Implemented in Goose Fork

```text
Session Context Window
┌─────────────────────────────────────────────────────────────┐
│ Token 0: System Prompt & Tool Signatures (PRESERVED)        │  <- strip_tools_inband = false
├─────────────────────────────────────────────────────────────┤
│ User Prompts & Agent Thoughts                               │  <- Hot Cache Hit
├─────────────────────────────────────────────────────────────┤
│ Tier 0: Masked Tool Outputs                                 │  <- Instant 40-75% token recovery
│   [output masked: 1,842 lines preserved in SQLite]          │     (0 LLM calls, 0 sec)
├─────────────────────────────────────────────────────────────┤
│ Recent Messages (Tail)                                      │  <- Unmasked context
└─────────────────────────────────────────────────────────────┘
                               ▲
                               │  Slot 1 Asynchronous Prefill
┌──────────────────────────────┴──────────────────────────────┐
│ Speculative Cache Head (Warm Head Swap: < 5 ms)             │
└─────────────────────────────────────────────────────────────┘
```

1. **Tier 0 Deterministic Fast Tool Masking (`compact --fast`)**:
   - Replaces verbose tool call and execution results with an in-place deterministic tombstone (`[output masked: ... lines preserved in SQLite]`).
   - Costs **0 LLM calls (0 seconds)** and instantly recovers **40% to 75%+** of the context window.
2. **Token-0 Tool Preservation (`strip_tools_inband: false`)**:
   - Keeps tool definitions intact during in-band summarization turns.
   - Guarantees **99.8%+ hot KV cache hit rates** on subsequent user turns.
3. **Thinking Token Suppression & Output Caps**:
   - Compaction requests enforce `ThinkingEffort::Off` (`enable_thinking = false`, `reasoning_effort = "none"`) and `max_tokens: 2048`.
   - Prevents models from spending thousands of tokens "thinking" about how to summarize.
4. **Speculative Asynchronous Cache Warming (`feat/kv-cache-warmer`)**:
   - Goose detects multi-slot capacity via `/slots` on the Lemonade server.
   - During human reading/typing idle time, Goose asynchronously prefills the compacted prefix into Slot 1.
   - When the user presses Enter, Goose opportunistically swaps the active session to the warm head in **< 5 ms** (versus an 18-second cold prefill).

---

## 4. Benchmarking Playbook

### A. Throughput Benchmark (`benchmark_throughput.py`)
Measures prompt evaluation speed (prefill tok/s), autoregressive generation speed (decode tok/s), and TTFT:
```powershell
python "$HOME\.config\llm\scripts\benchmark_throughput.py" --model "Qwen3.8-35B-A3B-Distill-GGUF-Q5_K_M" --lengths 1024 4096 16384 32768
```

### B. KV Cache Hit Latency Benchmark (`benchmark_cache_latency.py`)
Empirically verifies the latency reduction between cold prefill and hot cache hits:
```powershell
python "$HOME\.config\llm\scripts\benchmark_cache_latency.py" --model "Qwen3.8-35B-A3B-Distill-GGUF-Q5_K_M"
```
**Expected Results**:
- **Cold TTFT (8K Context)**: ~2,800 ms – 4,500 ms.
- **Warm Prefix TTFT (8K Cached)**: **< 15 ms** (> 99.5% latency reduction).
- **Opportunistic Warm Swap**: **< 5 ms**.

### C. Aider Code-Editing Benchmark (`run_aider_bench.py`)
Validates diff-format editing fidelity and autonomous self-healing via `--auto-test`:
```powershell
python "$HOME\.config\llm\scripts\run_aider_bench.py" --model "openai/Qwen3-Coder-30B-A3B-Instruct-GGUF"
```

---

## 5. Deployment & Configuration Quickstart

### 1. Load Shell Environment
In PowerShell:
```powershell
. "$HOME\.config\llm\shell\llm_env.ps1"
```
Or in Bash / Zsh:
```bash
source "$HOME/.config/llm/shell/llm_env.sh"
```

### 2. Synchronize Lemonade Server Options
Applies tuned context sizes and ROCm arguments to both `recipe_options.json` and `user_models.json`:
```powershell
python "$HOME\.config\lemonade\setup_lemonade_options.py"
```

### 3. Deploy Goose Configuration
```powershell
Copy-Item "$HOME\.config\goose\config.yaml.example" "$HOME\.config\goose\config.yaml"
```

### 4. Manage with `vcsh`
Use the included PowerShell `vcsh` function:
```powershell
vcsh list
vcsh llm-dotfiles status
vcsh llm-dotfiles commit -am "Update recipe"
vcsh llm-dotfiles push origin master
```

---

## 6. Model Inventory, Commit Pinning & Security Audits

All installed GGUF models are strictly pinned to exact Hugging Face snapshot commits and audited for malicious code execution risks.

- **Pinned Inventory & Audit Specifications**: Consult [`pinned-models.md`](.config/llm/docs/pinned-models.md) for the complete inventory of 21 models, full 40-character commit hashes, snapshot paths, and GGUF-Radar audit results.
- **Security Auditing (`gguf-radar`)**: All models have been scanned using [`gguf-radar`](https://github.com/BenGardiner/gguf-radar) v0.1.0 to verify zero malicious code execution, zero overlay payload data, zero nonzero slack bytes, and clean Jinja templates (**21 CLEAN, 0 SUSPICIOUS, 0 MALICIOUS**).
- **Lemonade Model Pinning Strategy**:
  - *Default Snapshot Isolation*: Models downloaded into `~/.cache/huggingface/hub/models--<org>--<repo>/snapshots/<commit_hash>/` remain pinned to that snapshot during normal inference because Lemonade resolves from the local snapshot directory without re-checking remote APIs.
  - *Immutable Local Path Pinning*: Models can be permanently locked against upstream remote changes or accidental re-pulls by setting `source: "local_path"` in `~/.config/lemonade/user_models.json` pointing directly to the snapshot GGUF file.

---

## 7. Chat Templates & Runtime Overrides

Embedded Jinja2 chat templates extracted directly from local GGUF models are archived under [`.config/llm/templates/`](.config/llm/templates/).

- **Template Catalog & Override Guide**: Refer to [`.config/llm/templates/README.md`](.config/llm/templates/README.md) for individual template specifications, SHA-256 checksums, tool-calling markers, and reasoning flags.
- **Runtime Overrides**:
  - *llama-server*: Pass `--chat-template-file <path-to-.jinja>` to override default tokenizer formatting.
  - *Lemonade*: Configure `llamacpp_args: "--chat-template-file ..."` in `recipe_options.json` or `user_models.json`.
  - *Thinking Suppression*: Customize templates to turn off `<think>` token generation during context compaction or tool evaluation.


