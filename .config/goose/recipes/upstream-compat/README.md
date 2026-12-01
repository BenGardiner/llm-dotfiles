# Upstream-Compatible Goose Recipe Backups

This directory preserves the untouched, full-guardrail Goose recipes that work cleanly with **stock upstream `aaif-goose/goose`** (without the personal fork at `https://github.com/BenGardiner/goose`).

## Why These Backups Exist

Several fork PRs (notably PRs `#12`, `#13`, and `#14`) move generic Windows PowerShell syntax rules, ripgrep (`rg`) turn-efficiency rules, and CRLF-preserving `edit` matching directly into Goose's `developer` extension. To avoid duplicating those prompts when running the fork build (`dev` branch), the active recipes in `../` trim the redundant generic guardrails.

Because upstream review and merge can take months, keep these backups intact whenever you run stock upstream Goose.

> **Safe directory layout:** Goose's recipe scanner (`scan_recipes_from_dir` in `summon.rs`) reads only top-level `.yaml`/`.json` files in `recipes/` and skips subdirectories, so keeping backups here does **not** create duplicate recipes in Goose.

## Restoring for Stock Upstream Goose

```powershell
Copy-Item "$HOME\.config\goose\recipes\upstream-compat\*.yaml" "$env:APPDATA\Block\goose\config\recipes\" -Force
```

Note on fork-only `settings:` fields when running stock upstream Goose:
- `compaction_threshold` (PR #4), `supports_vision` (PR #8), `max_tokens` (PR #9), and `thinking` (PR #10) are ignored cleanly by upstream `serde` deserialization (no `deny_unknown_fields`), though the underlying behavior (e.g. local vision image preservation and `thinking: false` for `vision-ocr`) requires the fork until those PRs land upstream. See [`../FORK.md`](../FORK.md) for the full PR list.
