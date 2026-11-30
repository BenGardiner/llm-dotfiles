#!/usr/bin/env bash
# POSIX / Bash / Zsh Environment Loader for Local LLMs, Goose, and Aider
# Source this file in your ~/.bashrc or ~/.zshrc:
#   source "$HOME/.config/llm/shell/llm_env.sh"

export EDITOR="vim"
export VISUAL="vim"
export GOOSE_PROMPT_EDITOR="vim"

export OPENAI_BASE_URL="http://127.0.0.1:13305/api/v1"
export OPENAI_API_BASE="http://127.0.0.1:13305/api/v1"
export OPENAI_API_KEY="not-needed"

export GOOSE_AUTO_FAST_COMPACT="auto"
export GOOSE_COMPACTION_MODE="inband"
export GOOSE_COMPACT_STRIP_TOOLS_INBAND="false"
export GOOSE_COMPACT_MAX_TOKENS="2048"
export GOOSE_AUTO_COMPACT_THRESHOLD="0.80"

# Optional alias for vcsh
if command -v vcsh >/dev/null 2>&1; then
    :
else
    vcsh() {
        local repo="$1"
        shift
        local gitdir="$HOME/.vcsh/${repo}.git"
        if [ ! -d "$gitdir" ]; then
            gitdir="$HOME/.config/vcsh/repo.d/${repo}.git"
        fi
        git --git-dir="$gitdir" --work-tree="$HOME" "$@"
    }
fi
