# Goose Operations, Inspection & Tuning Playbook

This document captures the concrete techniques, queries, and operational workflows used to inspect running Goose instances, diagnose wasted turns or stalls, tune recipes and local inference slots, and manage the `BenGardiner/goose` fork and upstream PRs on Windows 11.

---

## 1. Live Session & Subagent Forensics (`sessions.db`)

Goose persists all user sessions, child subagents, tool calls, tool responses, thinking traces, and token counts in SQLite at:

```text
%APPDATA%\Block\goose\data\sessions\sessions.db
```

### Read-Only Inspection Pattern
Always open `sessions.db` in **read-only URI mode** so live Goose processes never hit SQLite lock contention:

```python
import os, sqlite3
from pathlib import Path

db = Path(os.environ["APPDATA"]) / "Block" / "goose" / "data" / "sessions" / "sessions.db"
conn = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
conn.row_factory = sqlite3.Row
```

### Key Queries & Signals
1. **Recent sessions & subagent tree:**
   ```sql
   SELECT id, session_type, parent_session_id, name, total_tokens, created_at, updated_at
   FROM sessions
   ORDER BY updated_at DESC
   LIMIT 10;
   ```
   - `session_type = 'user'` identifies parent orchestrator sessions; `parent_session_id` links every spawned `sub_agent` session back to its parent.
2. **Per-turn audit (`messages` table):**
   Parse `content_json` for each message (`ORDER BY id ASC`) and track:
   - **Tool errors:** `toolResponse` items where `toolResult.status != "success"` or `toolResult.value.isError == True`, matched back to `toolRequest.id` to see the exact failing command or `edit` path.
   - **Delegation calls:** `toolRequest` where `name == "delegate"` — inspect `source`, `model`, `max_turns`, and `instructions` length to catch mismatched models or prompt-dumping.
   - **Runaway thinking:** Sum `len(item["thinking"])` across `thinking` blocks.
   - **`final_output` continuation nags:** Count occurrences of `"You replied with text without calling a tool"` or `"MUST call the \`final_output\`"` in `text` blocks (indicates narration-only turns).
   - **ANSI escape pollution:** Check for `"\x1b["` in `toolResponse` text.
3. **Stalled delegation elapsed time:**
   Compare `datetime.now(timezone.utc)` against `messages.created_timestamp` for the latest `delegate` `toolRequest`.

---

## 2. Inference Runtime & KV-Slot Inspection (`llama-server` / Lemonade)

### Probing Live `/slots`
Inspect active `llama-server.exe` instances directly on their local ports (`8001` = primary `Qwen3.8-35B`, `8002` = secondary model such as `K2-Horizon` or `Qwen3-Coder`):

```python
import json, urllib.request
with urllib.request.urlopen("http://127.0.0.1:8001/slots", timeout=3) as resp:
    for s in json.loads(resp.read()):
        nt = s.get("next_token") or [{}]
        print(s["id"], s["is_processing"], s["n_ctx"], nt[0].get("n_decoded"))
```

- **Runaway generation detector:** `is_processing=True` with `n_decoded` climbing past `10,000+` tokens indicates an uncapped `n_predict = -1` loop (fix by setting `max_tokens` in the recipe).

### Verifying Active Process Flags
```powershell
Get-CimInstance Win32_Process -Filter "Name='llama-server.exe'" |
    Select-Object ProcessId, CommandLine | Format-List
```

### Tuning & Reloading via Lemonade
- **Unified multi-slot KV cache (`Qwen3.8-35B-A3B-Distill-GGUF-Q5_K_M`):**
  `--ctx-size 262144 --parallel 3 --kv-unified --cache-ram 32768 --flash-attn on --cache-type-k q8_0 --cache-type-v q8_0 --batch-size 4096 --ubatch-size 1024`
  - `--kv-unified` shares one 262K KV pool across all 3 slots (`architect` + `scout`/`fast-coder` + background compaction warmer) without multiplying VRAM.
- **Sync & push options:**
  ```powershell
  python "$HOME\.config\lemonade\setup_lemonade_options.py"
  ```
- **Force reload when Goose is idle:**
  ```powershell
  lemonade.exe unload Qwen3.8-35B-A3B-Distill-GGUF-Q5_K_M
  lemonade.exe load Qwen3.8-35B-A3B-Distill-GGUF-Q5_K_M
  ```

---

## 3. Binary Verification & Safe Windows Deployment

### Confirming Which Binary Is Running
```powershell
Get-CimInstance Win32_Process -Filter "Name='goose.exe'" |
    Select-Object ProcessId, CreationDate, ExecutablePath | Format-List
Get-FileHash "$env:USERPROFILE\.local\bin\goose.exe",
             "C:\Users\Ben Gardiner\src\goose\target\release\goose.exe" -Algorithm SHA256
```

### Building & Swapping `goose.exe`
Always build `goose-cli` with `portable-default` (avoids `libclang` / `aws-lc-sys` `cmake` dependencies on Windows):

```powershell
cargo build --manifest-path "C:/Users/Ben Gardiner/src/goose/Cargo.toml" `
    -p goose-cli --no-default-features --features portable-default --release

$dest = "$env:USERPROFILE\.local\bin\goose.exe"
if (Test-Path "$dest.old") { Remove-Item "$dest.old" -Force -ErrorAction SilentlyContinue }
if (Test-Path $dest) { Move-Item $dest "$dest.old" -Force }
Copy-Item "C:/Users/Ben Gardiner/src/goose/target/release/goose.exe" $dest -Force
& $dest --version
```

---

## 4. Recipe Management, Role Tuning & Upstream Compatibility

- **Source of truth:** `llm-dotfiles\.config\goose\recipes\*.yaml`
- **Live runtime directory:** `%APPDATA%\Block\goose\config\recipes\*.yaml`
- **Untouched upstream backups:** `llm-dotfiles\.config\goose\recipes\upstream-compat\*.yaml`
  - Goose's `scan_recipes_from_dir` is non-recursive, so `upstream-compat/` never registers duplicate recipes.
- **Always validate YAML before syncing:**
  ```powershell
  python -c "import yaml; yaml.safe_load(open(r'C:\Users\Ben Gardiner\src\llm-dotfiles\.config\goose\recipes\architect.yaml', encoding='utf-8')); print('YAML_OK')"
  ```

### Key Recipe Tuning Levers
| Lever | Role / Purpose |
| :--- | :--- |
| `goose_model` pinning | Every recipe pins its own model; orchestrator omits `model=` in `delegate()` so recipe settings win. |
| `thinking: false` vs `true` | `false` for read-only `scout` and `vision-ocr`; `true` for `architect` and `fast-coder`. |
| `max_tokens` | Caps runaway slots (`2048` for `vision-ocr`, `4096` for `scout`, `12288` for `reasoner`). |
| `max_turns` | `6` for zero-tool `reasoner`; `10` for `vision-ocr`; `30` for `scout` / `fast-coder`. |
| `compaction_threshold` | `0.55` on 256K `architect` to stay ahead of memory-bandwidth decode slowdown. |
| File-reference delegation | Pass relative file paths to tool-capable subagents; inline payloads only for zero-tool `reasoner`. |

---

## 5. Fork & Upstream PR Management (`BenGardiner/goose`)

- **Branching model:**
  - `upstream/main`: official `aaif-goose/goose` `main`.
  - `main`: `upstream/main` + 1 squashed `README.md` commit indexing fork PRs.
  - `fix/*`, `feat/*`: atomic feature branches rebased on `upstream/main`.
  - `dev`: daily-driver integration branch integrating all active feature branches via sequential `--no-ff` merges.
  - `upstream/pr-<issue>-*`: dedicated, cleanly formatted branches rebased onto latest `upstream/main` for upstream submission once an issue reaches **Ready**.
- **Verification before pushing:**
  - `cargo fmt --all -- --check`
  - Targeted tests with `--no-default-features --features portable-default` (avoids `aws-lc-sys` `cmake` requirement on Windows).
- **GitHub API automation:** Authenticate via `git credential fill` (`protocol=https`, `host=github.com`) in Python `scratch/` scripts when `gh` CLI is absent.

---

## 6. Symptom → Root Cause → Fix Triage Table

| Symptom | Root Cause | Fix |
| :--- | :--- | :--- |
| `shell("@fast-coder")` parser error | `summon.rs` `"call that subagent"` wording | PR #15 (`delegate()` phrasing) |
| ANSI `\x1b[32;1m` noise in `pwsh` | `NO_COLOR` unset in `developer/shell.rs` | PR #16 (`NO_COLOR=1`) |
| 300s Python timeout `(no output)` | Piped Python stdout block-buffered | PR #16 (`PYTHONUNBUFFERED=1`) |
| Subagent aborts on Turn 1 preamble | Unconditional `MUST call final_output NOW` | PR #17 (nudge tool or `final_output`) |
| `edit` fails on Windows CRLF files | Literal LF vs CRLF mismatch | PR #12 (CRLF-preserving fallback) |
| `rg -r` / `head` / `tail` errors | Generic Unix hints on `pwsh` | PRs #13 & #14 (`ShellDialect` + `pwsh` rules) |
| `architect` delegates to `Qwen3-Coder` | `delegate()` passed mismatched `model=` | Dropped PR #3 + pinned `goose_model` |
| `reasoner` locks slot for 20+ min | Uncapped `n_predict = -1` | `max_tokens: 12288` in `reasoner.yaml` |
