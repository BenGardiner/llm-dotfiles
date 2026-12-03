# LLM & Agent Dotfiles (`llm-dotfiles`)

This repository manages local LLM runtime profiles, agent orchestration settings (Goose, Aider), hardware-specific performance tuning rationales, and automated benchmarking playbooks for the **AMD Ryzen AI MAX+ 395 (Strix Halo)** unified memory platform.

Managed via `vcsh` as a modular topic dotfile repository with target paths rooted under `~/.config/`.

---

## Repository Structure

```text
~/.config/
├── lemonade/
│   ├── recipe_options.json.template  # Tuned context, slot allocations, and ROCm batch options
│   ├── setup_lemonade_options.py     # Bi-directional synchronizer for Lemonade recipe and user_models options
│   └── check_processes.py            # Guardrail preventing GPU (llama-server) and NPU (flm) bus collisions
├── goose/
│   ├── FORK.md                       # Personal Goose fork (BenGardiner/goose) PR catalog, build guide & upstream fallback
│   ├── config.yaml.example           # Goose agent profile (fast compaction, token preservation, editor: vim)
│   ├── recipes/
│   │   ├── architect.yaml            # 256K planning recipe (compaction_threshold: 0.55; trimmed for fork PRs #12-#14)
│   │   ├── coder.yaml                # 128K focused implementation recipe
│   │   ├── reasoner.yaml          # K2-Horizon MoVA deep reasoning recipe (max_turns: 6)
│   │   ├── vision-ocr.yaml           # Gemma-4-12B OCR recipe (supports_vision: true, thinking: false, max_tokens: 2048)
│   │   └── upstream-compat/          # Untouched full-guardrail recipe backups for stock upstream aaif-goose/goose
│   └── hints/
│       └── AGENTS.md.template        # Context hint template for agentic project workspaces
├── aider/
│   ├── .aider.conf.yml.example       # Aider Lemonade server connection settings and vim editor binding
│   ├── .aider.model.settings.yml     # Model edit format mappings (whole vs diff)
│   ├── model_metadata.json           # Model token limits and zero-cost local metadata
│   └── POWERSHELL_GUIDE.md           # PowerShell command execution reference loaded via read: [...]
└── llm/
    ├── README.md                     # This file
    ├── docs/
    │   ├── hardware-rationales.md    # Strix Halo unified memory dynamics & per-model context allocations
    │   ├── compaction-architecture.md# Tier-0 tool masking, token-0 KV cache preservation & cache warming
    │   ├── benchmarking-playbook.md  # Empirical testing procedures for tok/s, TTFT, and cache reuse
    │   ├── pinned-models.md          # Pinned GGUF models, commit SHAs, security audits & Lemonade pinning
    │   ├── powershell-execution-guardrails.md # First-try command execution rules & empirical failure taxonomy
    │   └── goose-ops-and-tuning.md   # Live session forensics, KV-slot tuning, binary deploy & fork PR workflow
    ├── templates/
    │   ├── README.md                 # Chat template catalog, override guide, and customization recipes
    │   └── *.jinja                   # 15 extracted, pristine Jinja2 chat templates for drop-in overrides
    ├── scripts/
    │   ├── benchmark_throughput.py   # Automated prompt prefill and generation tok/s benchmark
    │   ├── benchmark_cache_latency.py# Cold vs warm-swapped TTFT cache hit evaluation
    │   └── run_aider_bench.py        # Automated test-driven code editing evaluation
    └── shell/
        ├── llm_env.ps1               # PowerShell profile loader (Goose, Lemonade, EDITOR=vim)
        ├── llm_env.sh                # POSIX/Bash equivalent loader
        └── vcsh.ps1                  # PowerShell helper function for vcsh repository management
```

---

## Quickstart

### 1. Load Shell Environment
In PowerShell:
```powershell
. "$HOME\.config\llm\shell\llm_env.ps1"
```
Or in Bash / Zsh:
```bash
source "$HOME/.config/llm/shell/llm_env.sh"
```

### 2. Synchronize Lemonade Recipes
Push the tuned 256K/128K contexts and ROCm options into both `recipe_options.json` and `user_models.json`:
```powershell
python "$HOME\.config\lemonade\setup_lemonade_options.py"
```

### 3. Deploy Goose Profile
Copy the example config into place:
```powershell
Copy-Item "$HOME\.config\goose\config.yaml.example" "$HOME\.config\goose\config.yaml"
```

### 4. Run Hardware & Cache Benchmarks
Verify throughput and KV cache reuse:
```powershell
python "$HOME\.config\llm\scripts\benchmark_throughput.py"
python "$HOME\.config\llm\scripts\benchmark_cache_latency.py"
```

---

## Hardware Profile Highlights: AMD Strix Halo
- **Processor**: AMD Ryzen AI MAX+ 395 (16 Zen 5 cores, 40 Compute Unit RDNA 3.5 iGPU, XDNA 2 NPU).
- **Unified Memory**: 128 GB LPDDR5X-8000 (256-bit bus, ~256 GB/s bandwidth).
- **Planner (`Qwen3.8-35B`)**: Runs at **256K context** with `--parallel 2 --kv-unified --cache-ram 16384` allowing Slot 0 for live sessions and Slot 1 for asynchronous compaction head prefilling.
- **Coder (`Qwen3-Coder-30B`)**: Strictly locked to **128K context** and `--parallel 1` to prevent VRAM allocation crashes.
- **Co-Residency Rule**: Never run GPU (`llama-server.exe`) and NPU (`flm.exe`) concurrently; verify state with `check_processes.py`.

---

## Model Inventory & Commit Pinning
For full Hugging Face snapshot commits, GGUF filenames, architectures, payload sizes, and GGUF-Radar audit results across all 21 models, see [`docs/pinned-models.md`](docs/pinned-models.md).

---

## Chat Templates & Runtime Overrides
For extracted Jinja2 chat templates and instructions on overriding templates in `llama-server` or Lemonade, see [`templates/README.md`](templates/README.md).

---

## Goose Fork & Upstream Compatibility
This setup runs against the personal Goose fork at [`https://github.com/BenGardiner/goose`](https://github.com/BenGardiner/goose) (`dev` integration branch, 14 atomic PRs rebased on `aaif-goose/goose` `main` covering ancestor hint dedup, `delegate()` model overrides & prompt clarity, fast Tier-0/in-band compaction, local vision/thinking/max_tokens recipe settings, and Windows PowerShell/CRLF/ripgrep/`NO_COLOR` developer extension fixes).

- For the full PR table and build instructions, see [`../goose/FORK.md`](../goose/FORK.md).
- For untouched recipe backups that keep full Windows PowerShell/ripgrep/CRLF prompt guardrails when running **stock upstream Goose**, see [`../goose/recipes/upstream-compat/`](../goose/recipes/upstream-compat/).

