# PowerShell Environment Loader for Local LLMs, Goose, Aider, and Antigravity
# Source this file in your Microsoft.PowerShell_profile.ps1:
#   . "$HOME\.config\llm\shell\llm_env.ps1"

# Set Editor bindings
$env:EDITOR = "vim"
$env:VISUAL = "vim"
$env:GOOSE_PROMPT_EDITOR = "vim"

# Local Lemonade Server Endpoints
$env:OPENAI_BASE_URL = "http://127.0.0.1:13305/api/v1"
$env:OPENAI_API_BASE = "http://127.0.0.1:13305/api/v1"
$env:OPENAI_API_KEY = "not-needed"

# Goose Fast & In-Band Compaction Defaults
$env:GOOSE_AUTO_FAST_COMPACT = "auto"
$env:GOOSE_COMPACTION_MODE = "inband"
$env:GOOSE_COMPACT_STRIP_TOOLS_INBAND = "false"
$env:GOOSE_COMPACT_MAX_TOKENS = "2048"
$env:GOOSE_AUTO_COMPACT_THRESHOLD = "0.80"

# Import vcsh helper function
. "$PSScriptRoot\vcsh.ps1"

Write-Host "[llm_env] LLM runtime environment loaded (EDITOR=vim, Goose Compaction=auto/inband, Lemonade=127.0.0.1:13305)" -ForegroundColor Green
