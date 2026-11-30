# Windows PowerShell & First-Try Command Execution Guardrails

Based on empirical analysis of 9,726 agent command executions in local sessions, this document outlines mandatory command patterns to ensure first-try success on Windows PowerShell.

---

## 1. Path Quoting & Path Separator Rules

### Problem
- Paths containing spaces (e.g. `C:\Users\Ben Gardiner\...`) run without quotes cause PowerShell to treat `C:\Users\Ben` as the command executable and `Gardiner` as an argument (`The term 'C:\Users\Ben' is not recognized`).
- Windows backslashes in Python/JSON string literals cause escape sequence corruption: specifically, `\f` is evaluated as a form-feed character (`\x0c`), mutating `\envs\finsim\` into `\envsinsim\` (53 observed failures in logs).

### Guardrail
1. **Always wrap paths in double quotes**:
   ```powershell
   & "C:\Users\Ben Gardiner\miniconda3\envs\aider\Scripts\aider.exe"
   ```
2. **Always use forward slashes `/` in file path arguments**:
   ```powershell
   python finsim/data/private/scenarios/crash_stress.py
   ```
   Forward slashes are fully supported by Windows kernel APIs, PowerShell, and Python, and are immune to `\f`, `\t`, `\n`, `\b` escape corruptions.

---

## 2. Environment Variables: PowerShell vs POSIX

### Problem
Agents frequently attempt to set inline environment variables using POSIX/Bash syntax:
```bash
# FAILS ON POWERSHELL with ParserError:
FINSIM_DATA_MODE=private python script.py
```

### Guardrail
Always use PowerShell's `$env:` drive syntax:
```powershell
$env:FINSIM_DATA_MODE="private"; python script.py
```

---

## 3. Ripgrep (`rg`) Syntax Rules on PowerShell

### Problem
Ripgrep caused 443 command failures due to two common misconceptions:
1. **Over-escaping alternation (`\|`)**: In basic regex (`grep`/`sed`), pipes are escaped. But in `ripgrep` (Rust regex engine), `|` is the alternation operator. Escaping it as `\|` matches a literal `|` character in code, resulting in 0 matches and exit code 1.
2. **Unquoted pipes**: Running `rg pattern1|pattern2 file.py` without quotes causes PowerShell to treat `|` as a shell pipeline!

### Guardrail
1. **Never escape alternation pipes in `rg`**:
   ```powershell
   # CORRECT:
   rg -n "def run|_step|asset_config" finsim/simulation/scenario.py

   # WRONG (matches literal '|'):
   rg -n "def run\|_step\|asset_config" finsim/simulation/scenario.py
   ```
2. **Always quote the regex pattern**:
   ```powershell
   rg "patternA|patternB" path/to/file
   ```
3. **Handle Exit Code 1 cleanly**: Ripgrep returns exit code 1 when no lines match. Verify the pattern before assuming a tool crash.

---

## 4. Grounding on Builtin PowerShell Cmdlets (No Hallucinations)

### Problem
Agents frequently hallucinate non-existent cmdlets or attempt to run Unix utilities not present on standard Windows systems:
- Hallucinated cmdlets: `Get-Lines` (34 failures), `Get-Line` (11 failures), `Take` (5 failures), `Get-StopAt` (5 failures), `Find-String`.
- Missing Unix utilities: `grep`, `head`, `tail`, `wc`, `sed`, `awk`.

### Guardrail Reference Table

| Intended Action | FORBIDDEN / Hallucinated | REQUIRED PowerShell Pattern |
| :--- | :--- | :--- |
| **Limit output stream** | `... \| head -n 30`<br>`... \| Get-Lines -First 30`<br>`... \| Take 30` | `... \| Select-Object -First 30` |
| **Tail output stream** | `... \| tail -n 20` | `... \| Select-Object -Last 20` |
| **Read head of file** | `head -n 50 file.txt` | `Get-Content file.txt -Head 50` |
| **Read tail of file** | `tail -n 50 file.txt` | `Get-Content file.txt -Tail 50` |
| **Count lines** | `... \| wc -l`<br>`Get-LineCount file.txt` | `(... \| Measure-Object -Line).Lines` |
| **Search file content** | `grep -n "foo" file.py`<br>`Find-String "foo"` | `rg -n "foo" file.py`<br>or `Select-String -Pattern "foo" file.py` |
| **Check file existence**| `test -f file.txt` | `Test-Path "file.txt"` |

---

## 5. Scratch Scripts over Inline `python -c "..."`

### Problem
Passing multi-line or quote-heavy Python code via `python -c "..."` on PowerShell triggers escaping collisions:
- Single quotes containing contractions (`don't`) or double quotes break PowerShell's command parser (`ParserError: Expressions are only allowed as the first element of a pipeline`).
- PowerShell variable interpolation (`$var`) mangles Python variables.

### Guardrail
- If Python logic exceeds 1 single expression or requires nested quotes/loops:
  1. Write the code to a temporary script under `scratch/<name>.py`.
  2. Execute `python scratch/<name>.py`.
  3. Clean up or preserve the script.

---

## 6. CLI Flag Grounding (Query `--help` First)

### Problem
Agents guessed CLI flags on project tools (`finsim solve --prob 0.98` vs `--survival`, `--output` vs `-o`), generating usage errors (54 failures).

### Guardrail
- Never guess optional flags or subcommands.
- If uncertain of an argument signature, always execute `<command> <subcommand> --help` first.

---

## 7. Git Bare Worktree (`vcsh`) Working Directory Anchoring

### Problem
In bare git repositories (e.g. `vcsh` repositories like `~/.vcsh/llm-dotfiles.git`), running:
```powershell
git --git-dir="$HOME/.vcsh/repo.git" --work-tree="$HOME" add .config/...
```
evaluates relative pathspecs against the shell's **current working directory**, NOT the worktree root (`$HOME`), causing `fatal: pathspec '...' did not match any files`.

### Guardrail
Always invoke with `-C "$HOME"`:
```powershell
git -C "$HOME" --git-dir="$HOME/.vcsh/repo.git" --work-tree="$HOME" add .config/...
```
