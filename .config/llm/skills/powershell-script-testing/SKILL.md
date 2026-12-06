---
name: powershell-script-testing
description: Write and test PowerShell scripts before they reach a Windows machine. Use for any .ps1 deliverable, diagnostic script, setup script, or script change, and whenever a script failed on first run on Windows. Runs four gates on this host (parse, lint, unit, live-run plan) and labels exactly which verification level was actually achieved — never claim "tested" from parsing alone.
---

# PowerShell Script Testing

## Why this skill exists

Scripts used to reach the user's Windows laptop after a structural
read-through only, because this host had no PowerShell. The user was
the first execution environment, so every trip cost a round trip: error
text back, fix, re-deliver. This skill closes that loop. It is a
**deliverable gate**, not a routine-command gate: it applies to scripts
being shipped, not to every pwsh one-liner that already works.

## Tooling (installed and proven 2026-10-27)

| Tool | Version | Location |
|---|---|---|
| pwsh (portable tarball) | 7.6.9 | `~/workspace/tools/pwsh/pwsh` |
| Pester | 5.7.1 (pinned) | `~/.local/share/powershell/Modules/Pester/5.7.1` |
| PSScriptAnalyzer | 1.24.0 (pinned) | `~/.local/share/powershell/Modules/PSScriptAnalyzer/1.24.0` |

The pwsh directory lives in home, so it **survives VM replacement**;
the modules live in home too. The user's laptop runs pwsh 7.6.7 — a
minor-version gap that does not affect parse/lint results, but note it
in delivery reports when it matters.

Install notes (this host only):

- `Install-Module Pester -RequiredVersion 5.7.1` works via PSGallery.
- `Install-Module PSScriptAnalyzer` fails on this host with a spurious
  "No space left on device" even with gigabytes free. Workaround that
  works: download the nupkg from PSGallery with curl and extract it
  into `~/.local/share/powershell/Modules/PSScriptAnalyzer/1.24.0/`,
  skipping `_rels/`, `[Content_Types].xml`, and the `.nuspec`. Then
  `Import-Module PSScriptAnalyzer` succeeds. Do not chase the disk
  error; it is not a disk problem.
- Re-verify with `pwsh -NoProfile -Command '$PSVersionTable.PSVersion'`
  and `Get-Module -ListAvailable Pester, PSScriptAnalyzer` after any
  VM replacement.

## The four gates

Run in order. A later gate never excuses a failed earlier one.

### Gate 1 — Parse (must pass before delivery, no exceptions)

```powershell
$tokens = $null; $errors = $null
[void][System.Management.Automation.Language.Parser]::ParseFile($file, [ref]$tokens, [ref]$errors)
$errors.Count # must be 0
```

Parsing executes nothing, so it is safe for any script, including
ones that write to the registry or services. This gate alone would
have caught every "script trips on first run" failure shipped before
this skill existed. The runner script `scripts/Invoke-PsScriptGates.ps1`
runs it over a file or a directory.

### Gate 2 — Lint (PSScriptAnalyzer, pinned settings)

```powershell
Import-Module PSScriptAnalyzer
Invoke-ScriptAnalyzer -Path $file -Settings ./PSScriptAnalyzer.psd1
```

Rules:

- **Error findings fail the gate.** Fix them; do not ship around them.
- **Warning findings must be dispositioned, not ignored**: fix, or
  suppress with a reason via
  `[Diagnostics.CodeAnalysis.SuppressMessage(...)]`. A bare list of
  unexamined warnings is a failed gate.
- The shipped settings file excludes `PSAvoidUsingWriteHost` only.
  Interactive diagnostic scripts must talk to the user on the console;
  `Write-Host` is the deliberate choice there, and the rule would
  otherwise drown the real findings. For non-interactive scripts,
  prefer `Write-Output` / `Write-Information` and do not carry the
  exclusion over without saying so.
- Calibration from real scripts (2026-10-27): the keyboard
  state-space diagnostic parses clean and lints with **0 Errors and
  30 Warnings**, nearly all intentional `Write-Host` output plus two
  deliberate empty catch blocks on probe reads. That is a pass with
  dispositions, not a failure — and the report must say so.

### Gate 3 — Unit tests (Pester, mocked Windows surface)

Only logic that lives in functions can be tested. Top-level script
code cannot. So:

- Factor pure logic into functions: state prediction, comparison,
  flagging, output shaping. Keep the Windows-only reads behind
  small wrapper functions.
- Test file convention: `Foo.Tests.ps1` next to `Foo.ps1`;
  `Describe` / `Context` / `It`; `BeforeAll` setup; `Mock` for every
  external dependency; `Should -Invoke` to verify calls;
  `$TestDrive` for file output; `InModuleScope` for script-internal
  state.
- Mock the Windows surface, never the logic under test:
  `Mock Get-ItemProperty`, `Mock Get-Service`,
  `Mock Get-CimInstance`, and stub any user32/PInvoke wrapper. Feed
  canned registry / service / API states and assert the snapshot and
  flag logic. See `examples/SlateCell.Tests.ps1` for the pattern:
  a parser test plus a mocked agree/disagree cell test.
- Run: `Invoke-Pester -Path <tests> -Output Detailed`. A failing
  test fails the gate. Coverage (`-CodeCoverage`) is useful for
  decision branches; a raw percentage target is not required for
  diagnostic scripts — branch coverage of the flag logic is.

### Gate 4 — Live run (never on this host, never assumed)

Linux pwsh cannot execute Windows-only paths: registry, WMI/CIM,
user32 P/Invoke, touch-keyboard window checks, folio/dock states.
Those need one of, in order of preference:

1. Windows Sandbox or a throwaway VM (fits the standing rule that
   model-written code never runs on the Windows host itself).
2. The user's laptop, run by the user, with the script delivered as
   a file and a precise "send back" list (output folder, logs, error
   text).
3. A Windows CI runner (e.g. GitHub Actions `windows-latest`) for
   lint + unit levels only — it proves nothing about live hardware
   states.

The delivery report must name the level actually achieved, using
this table and no other wording:

| Level | Where | What it proves |
|---|---|---|
| Parse | This host | Syntax valid, no parse errors |
| Lint | This host | No Error findings under pinned rules; warnings dispositioned |
| Unit (mocked) | This host | Pure logic correct against canned Windows states |
| Live run | Sandbox/VM or laptop | Real registry/WMI/PInvoke behaviour, real hardware states |

Never write "tested" without the level. Parse + lint alone is
"parse- and lint-checked", not "tested".

## Authoring rules (what the gates enforce, in prose)

These rules are adapted from GuanKr/pwsh-pitfalls
(https://github.com/GuanKr/pwsh-pitfalls, MIT) — a reactive
failure-repair skill for pwsh commands, measured on Windows 10 +
PowerShell 7. That skill fixes commands that already failed; this
skill stops scripts failing in the first place. The two complement
each other; when a script does fail live, read the matching
pwsh-pitfalls trap before changing anything.

- **Deliver scripts as files, never pasted in chat.** Chat clients
  mangle scripts (smart quotes are real PowerShell string
  delimiters — a curly quote inside a double-quoted string
  terminates it early and the parser error points elsewhere).
- **Full cmdlet names, no aliases** (`ls`, `?`, `%`) in saved
  scripts. Compare with null on the left: `$null -eq $x`.
- **Paths**: always `-LiteralPath` for exact paths (square brackets
  are wildcards under `-Path`); compose with `Join-Path`, never
  string concatenation. `Remove-Item -Recurse` only on a resolved
  absolute path, previewed with `-WhatIf` first.
- **Exit codes have two type systems**: `$?` is a Boolean, never
  compare it with `-eq 1`; native programs report via
  `$LASTEXITCODE`, cmdlets leave it untouched. Test failure as
  `if (-not $?)` for cmdlets, `if ($LASTEXITCODE -ne 0)` for
  external programs.
- **Encoding is a boundary problem, twice over**: save scripts as
  UTF-8 (with BOM if a Windows PowerShell 5.1 runner is possible —
  5.1 parses BOM-less UTF-8 with the ANSI codepage and mangles
  non-ASCII; pwsh 7 reads BOM-less UTF-8 natively). When a native
  tool round-trips non-ASCII, set *that tool's* encoding flag
  explicitly; do not assume the shell fixed it. When bytes must
  survive untouched (dumps, checksums), skip text entirely and copy
  the process's raw output stream to a file.
- **Execution policy, one-shot only**: `pwsh -ExecutionPolicy Bypass
  -File .\script.ps1`. Never set a machine-wide policy, never
  Unrestricted as a default.
- **Native-program arguments**: prefer space-separated or `=` form
  (`-h 127.0.0.1`, `--host=127.0.0.1`); compact flags like
  `-h127.0.0.1` can arrive split. Quote compact flags only when the
  tool insists.
- **No Unix idioms that do not exist in pwsh**: `Select-String` has
  no `-Recurse` (enumerate with `Get-ChildItem -Recurse -File`
  first); bare `find` is Windows `find.exe`, a text search, not a
  file search; `<` redirection is a hard ParserError — pipe stdin
  instead (`Get-Content query.sql | prog`).
- **Backticks and case**: a backtick inside double quotes escapes
  the next character, so any string containing a backtick is a
  single-quoted string. Variable names are case-insensitive —
  `$RB` and `$rb` are the same variable; name values
  unambiguously, and when a method-overload error appears, check
  for a silently overwritten argument before the signature.
- **State-changing steps get `-ErrorAction Stop` or try/catch.**
  Do not repeat a failed shape unchanged: re-read the error and
  change one thing per retry. Never `Invoke-Expression` on
  untrusted input; pass arguments as arrays.
- **Read-only contract for diagnostic scripts**: a diagnostic
  snapshot script must not write to the registry, services, or
  G-Helper state — it records, and the user changes state between
  cells. Prove it with a test: mock the write cmdlets to throw and
  assert they are never invoked.

## Delivery checklist (every .ps1 handover)

1. File delivered (never chat paste), with run instructions.
2. Gate 1 result: parse errors = 0, or delivery blocked.
3. Gate 2 result: Error count, warning count, and each warning's
   disposition (fixed / suppressed-with-reason).
4. Gate 3 result: tests run and passed, or "no factorable logic —
   unit gate not applicable" with the reason stated.
5. Gate 4 status: live run still owed, where it will run, and
   exactly what to send back (output folder, logs, error text).
6. Verification level named from the table above, nothing grander.

## What this skill does not do

- It does not make Linux pwsh execute Windows-only code. Gate 4
  stays open until a Windows environment runs the script.
- It does not gate routine pwsh commands that already work. No
  behaviour tax on working commands — that is the pwsh-pitfalls
  non-trigger contract, adopted here.
- It does not replace the user's live run for hardware-dependent
  scripts (folio, dock, G-Helper logs). It makes that run the
  *second* execution, not the first.
