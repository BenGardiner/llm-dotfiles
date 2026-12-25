oh-my-posh init --config 'onehalf.minimal' pwsh | Invoke-Expression

. "$HOME\.local\bin\vcsh.ps1"

# Local LLM environment (llm-dotfiles)
. "$HOME\.config\llm\shell\llm_env.ps1"
Set-Alias vi vim

#region Goose Local LLM Aliases
# NOTE: Models are assigned by the recipe definitions (single source of truth).
# Do NOT add --model flags here; edit the recipes in
# %APPDATA%\Block\goose\config\recipes\ instead.
$env:GOOSE_SHELL = "pwsh"

# 1. Architectural Planner (Qwen4-35B @ 256K on Radeon iGPU with Coder Delegation)
function goose-arch {
    $prevCtx = $env:GOOSE_CONTEXT_LIMIT
    $prevPrv = $env:GOOSE_PROVIDER
    try {
        $env:GOOSE_CONTEXT_LIMIT = 262144
        $env:GOOSE_PROVIDER = "openai"
        goose run --recipe architect --provider openai -s @args
    } finally {
        if ($null -ne $prevCtx) { $env:GOOSE_CONTEXT_LIMIT = $prevCtx } else { Remove-Item env:\GOOSE_CONTEXT_LIMIT -ErrorAction SilentlyContinue }
        if ($null -ne $prevPrv) { $env:GOOSE_PROVIDER = $prevPrv } else { Remove-Item env:\GOOSE_PROVIDER -ErrorAction SilentlyContinue }
    }
}

# 1b. Deep Reasoning & Logic Auditor (K2-Horizon MoVA 36B @ 64K on Radeon iGPU)
function goose-k2 {
    $prevCtx = $env:GOOSE_CONTEXT_LIMIT
    $prevPrv = $env:GOOSE_PROVIDER
    try {
        $env:GOOSE_CONTEXT_LIMIT = 65536
        $env:GOOSE_PROVIDER = "openai"
        goose run --recipe reasoner --provider openai -s @args
    } finally {
        if ($null -ne $prevCtx) { $env:GOOSE_CONTEXT_LIMIT = $prevCtx } else { Remove-Item env:\GOOSE_CONTEXT_LIMIT -ErrorAction SilentlyContinue }
        if ($null -ne $prevPrv) { $env:GOOSE_PROVIDER = $prevPrv } else { Remove-Item env:\GOOSE_PROVIDER -ErrorAction SilentlyContinue }
    }
}

# 2. Production Deep Coder (model per gpu-coder recipe @ 128K on Radeon iGPU)
function goose-code {
    $prevCtx = $env:GOOSE_CONTEXT_LIMIT
    $prevPrv = $env:GOOSE_PROVIDER
    try {
        $env:GOOSE_CONTEXT_LIMIT = 131072
        $env:GOOSE_PROVIDER = "openai"
        goose run --recipe gpu-coder --provider openai -s @args
    } finally {
        if ($null -ne $prevCtx) { $env:GOOSE_CONTEXT_LIMIT = $prevCtx } else { Remove-Item env:\GOOSE_CONTEXT_LIMIT -ErrorAction SilentlyContinue }
        if ($null -ne $prevPrv) { $env:GOOSE_PROVIDER = $prevPrv } else { Remove-Item env:\GOOSE_PROVIDER -ErrorAction SilentlyContinue }
    }
}

# 2b. Frontier Production Coder (Qwen3-Coder-Next @ 64K on Radeon iGPU)
function goose-next {
    $prevCtx = $env:GOOSE_CONTEXT_LIMIT
    $prevPrv = $env:GOOSE_PROVIDER
    try {
        $env:GOOSE_CONTEXT_LIMIT = 65536
        $env:GOOSE_PROVIDER = "openai"
        goose run --recipe next-coder --provider openai -s @args
    } finally {
        if ($null -ne $prevCtx) { $env:GOOSE_CONTEXT_LIMIT = $prevCtx } else { Remove-Item env:\GOOSE_CONTEXT_LIMIT -ErrorAction SilentlyContinue }
        if ($null -ne $prevPrv) { $env:GOOSE_PROVIDER = $prevPrv } else { Remove-Item env:\GOOSE_PROVIDER -ErrorAction SilentlyContinue }
    }
}

# 3. High-Speed Hybrid Background Worker (Qwen3-4B-Hybrid @ 32K on NPU + iGPU)
function goose-bg {
    $prevCtx = $env:GOOSE_CONTEXT_LIMIT
    $prevPrv = $env:GOOSE_PROVIDER
    try {
        $env:GOOSE_CONTEXT_LIMIT = 32768
        $env:GOOSE_PROVIDER = "openai"
        goose run --recipe npu-background --provider openai -s @args
    } finally {
        if ($null -ne $prevCtx) { $env:GOOSE_CONTEXT_LIMIT = $prevCtx } else { Remove-Item env:\GOOSE_CONTEXT_LIMIT -ErrorAction SilentlyContinue }
        if ($null -ne $prevPrv) { $env:GOOSE_PROVIDER = $prevPrv } else { Remove-Item env:\GOOSE_PROVIDER -ErrorAction SilentlyContinue }
    }
}

# 4. Ultra-Fast Coder (model per fast-coder recipe @ 128K on Radeon iGPU)
function goose-fast {
    $prevCtx = $env:GOOSE_CONTEXT_LIMIT
    $prevPrv = $env:GOOSE_PROVIDER
    try {
        $env:GOOSE_CONTEXT_LIMIT = 131072
        $env:GOOSE_PROVIDER = "openai"
        goose run --recipe fast-coder --provider openai -s @args
    } finally {
        if ($null -ne $prevCtx) { $env:GOOSE_CONTEXT_LIMIT = $prevCtx } else { Remove-Item env:\GOOSE_CONTEXT_LIMIT -ErrorAction SilentlyContinue }
        if ($null -ne $prevPrv) { $env:GOOSE_PROVIDER = $prevPrv } else { Remove-Item env:\GOOSE_PROVIDER -ErrorAction SilentlyContinue }
    }
}
#endregion