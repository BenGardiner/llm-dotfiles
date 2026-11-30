# Aider PowerShell Execution Guide (Windows Environment)

When running test commands, linter checks, or shell verifications on Windows, follow these mandatory rules:

1. **Path Quoting**: Always quote executable paths and file paths containing spaces:
   `& "C:\Users\Ben Gardiner\..."`
2. **Forward Slashes**: Always use forward slashes `/` in path arguments (e.g. `tests/test_model.py`) to prevent `\f` (form-feed) or `\t` escape sequence corruption.
3. **Environment Variables**: Use PowerShell `$env:VAR="val"; cmd`, never POSIX `VAR=val cmd`.
4. **Ripgrep (`rg`) Syntax**:
   - In `rg`, `|` is alternation. Never escape as `\|` (matches literal pipe).
   - Always quote the regex pattern: `rg "foo|bar" path/`.
5. **No Hallucinated Cmdlets**:
   - Line limits: Use `Select-Object -First N` or `Get-Content <file> -Head N`. Never use `head`, `tail`, `Get-Lines`, or `Take`.
   - Content search: Use `rg` or `Select-String -Pattern "<regex>"`. Never use `grep`.
6. **Scratch Scripts**: Write Python verification logic to `scratch/<name>.py` rather than complex inline `python -c "..."` one-liners.
7. **CLI Flag Verification**: Never guess CLI arguments; run `<command> --help` to confirm options.
