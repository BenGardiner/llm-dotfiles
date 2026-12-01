# Goose Personal Fork (`BenGardiner/goose`)

- **Fork Repository:** `https://github.com/BenGardiner/goose`
- **Upstream Repository:** `https://github.com/aaif-goose/goose` (formerly `block/goose`)
- **Local Clone:** `C:\Users\Ben Gardiner\src\goose`

## Branching Model

| Branch | Purpose |
| :--- | :--- |
| `upstream/main` | Tracks official `aaif-goose/goose` `main`. |
| `main` | Tracks `upstream/main` plus **1 squashed `README.md` commit** indexing all fork PRs. |
| `fix/*`, `feat/*` | **14 atomic feature branches**, each rebased directly onto `upstream/main` for clean upstream submission once issues reach `Ready`. |
| `dev` | **Daily-driver integration branch**, rooted on `upstream/main` with all 14 feature branches integrated sequentially via `--no-ff` merges. Build `~/.local/bin/goose.exe` from `dev`. |

## What the Fork Does (All 14 PRs)

| Fork PR | Branch | Category | Summary |
| :---: | :--- | :--- | :--- |
| **#2** | `fix/hints-ancestor-dedup` | Bugfix | Canonicalizes and deduplicates ancestor `.goosehints` / `AGENTS.md` files during directory traversal (prevents 50k–90k token duplication). *(Upstream PR #13223 in review)* |
| **#3** | `fix/summon-delegate-model-override` | Bugfix | Honors explicit `model` and `provider` arguments passed to Summon `delegate()` instead of falling back to the parent session model. |
| **#4** | `feat/recipe-compaction-threshold` | Feature | Adds `recipe.settings.compaction_threshold` (and ACP plumbing) so 256K planning recipes (e.g. `0.55`) and 128K coding recipes can tune compaction independently. |
| **#5** | `feat/tier0-fast-compaction` | Feature | Implements Tier-0 deterministic observation masking (`/compact --fast`), `llama-server` `/slots` probing, async background KV cache warmer (`🫠`), hysteresis-gated auto fast-compaction (`GOOSE_AUTO_FAST_COMPACT`), `< 5 ms` warm-head swaps, and delta-based SQLite token accounting. |
| **#7** | `feat/inband-compaction` | Bugfix | Preserves tool definitions during in-band compaction (`strip_tools_inband = false` by default) to keep Token-0 KV cache hot, disables thinking (`ThinkingEffort::Off`), maps `ThinkingEffort::Off` for non-native OpenAI-compatible servers (`chat_template_kwargs.enable_thinking: false` + `reasoning_effort: "none"`), and enforces a `max_tokens: 2048` summary cap. |
| **#8** | `fix/openai-compatible-vision-support` | Bugfix | Prevents `read_image` payloads from being silently stripped on local OpenAI-compatible vision models (`gemma-4`, `qwen-vl`, `llava`, `pixtral`, etc.) and adds `recipe.settings.supports_vision`. |
| **#9** | `fix/recipe-max-tokens-and-vision-cap` | Bugfix | Defaults unrecognized local vision models to `max_tokens: 4096` (preventing runaway `n_predict = -1` GPU lockups on `llama-server`) and adds `recipe.settings.max_tokens`. |
| **#10** | `feat/recipe-thinking` | Feature | Adds `recipe.settings.thinking: Option<bool>` (e.g. `thinking: false` in `vision-ocr.yaml`) mapped to `ThinkingEffort::Off`/`Medium` to eliminate OCR thought-budget starvation without disabling reasoning globally. |
| **#11** | `fix/windows-test-warnings` | Bugfix | Resolves 7 Windows `#[cfg(unix)]` test build warnings (`unused_imports`, `unused_variables`, `dead_code`) in `crates/goose`. |
| **#12** | `fix/developer-edit-crlf-matching` | Bugfix | Adds a CRLF-preserving fallback in `developer::edit::string_replace()` so LF tool-call payloads match Windows CRLF files cleanly without corrupting line endings. |
| **#13** | `feat/developer-shell-dialect-guidance` | Feature | Introduces a canonical `ShellDialect` enum (`PowerShell`, `Cmd`, `Posix`) in the `developer` extension and tailors instructions, `rg` detection, and truncation notices to the active shell (`pwsh`/`powershell` vs `cmd` vs POSIX). |
| **#14** | `feat/developer-powershell-turn-efficiency` | Feature | Adds compact PowerShell, ripgrep (`rg`), and `edit` turn-efficiency guardrails strictly when `GOOSE_SHELL` is `pwsh` or `powershell` (zero prompt overhead on Unix/`cmd`). |
| **#15** | `fix/summon-delegate-prompt-clarity` | Bugfix | Replaces ambiguous `"call that subagent"` / `"call it"` wording in `summon.rs` with explicit `` `delegate()` to that subagent `` phrasing and forbids running `@<name>` as a shell command. |
| **#16** | `fix/developer-shell-no-color` | Bugfix | Sets `NO_COLOR=1` in the `developer` shell environment (`AGENT_ENVIRONMENT`) so PowerShell 7 and CLI tools emit clean plain text without ANSI escape noise. |

## Building & Installing from `dev`

```powershell
cd "C:\Users\Ben Gardiner\src\goose"
git checkout dev
cargo build -p goose-cli --no-default-features --features portable-default --release

# Swap into ~/.local/bin/goose.exe (safe even if a binary was recently run)
$dest = "$env:USERPROFILE\.local\bin\goose.exe"
if (Test-Path "$dest.old") { Remove-Item "$dest.old" -Force }
if (Test-Path $dest) { Move-Item $dest "$dest.old" -Force }
Copy-Item "target\release\goose.exe" $dest -Force
& $dest --version
```

## Switching Back to Stock Upstream Goose

Because PRs `#12`, `#13`, and `#14` move generic Windows PowerShell/ripgrep/CRLF guardrails into Goose itself, active recipes in `recipes/` trim those generic rules to save prompt tokens.

Full, untouched backups that work with stock upstream Goose are preserved in [`recipes/upstream-compat/`](recipes/upstream-compat/):

```powershell
Copy-Item "$HOME\.config\goose\recipes\upstream-compat\*.yaml" "$env:APPDATA\Block\goose\config\recipes\" -Force
```

See [`recipes/upstream-compat/README.md`](recipes/upstream-compat/README.md) for details.
