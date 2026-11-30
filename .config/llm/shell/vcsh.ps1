<#
.SYNOPSIS
    vcsh wrapper for PowerShell on Windows.
.DESCRIPTION
    Emulates the core operations of vcsh (Version Control System for $HOME)
    by executing Git commands with --git-dir set to ~/.vcsh/<repo>.git and --work-tree set to $HOME.
.EXAMPLE
    vcsh llm-dotfiles status
    vcsh vim-dotfiles commit -am "update vimrc"
    vcsh list
#>

function vcsh {
    param(
        [Parameter(Mandatory = $false, Position = 0)]
        [string]$Repo,

        [Parameter(ValueFromRemainingArguments = $true)]
        [string[]]$GitArgs
    )

    $vcshDir = Join-Path $HOME ".vcsh"
    if (-not (Test-Path $vcshDir)) {
        New-Item -ItemType Directory -Path $vcshDir -Force | Out-Null
    }

    if (-not $Repo -or $Repo -eq "list") {
        Write-Host "Configured vcsh repositories in $($vcshDir):" -ForegroundColor Cyan
        Get-ChildItem -Path $vcshDir -Filter "*.git" -Directory | ForEach-Object {
            $name = $_.BaseName
            Write-Host "  - $name"
        }
        return
    }

    if ($Repo -eq "init") {
        if (-not $GitArgs) {
            Write-Error "Usage: vcsh init <repo-name>"
            return
        }
        $newRepo = $GitArgs[0]
        $gitDir = Join-Path $vcshDir "$newRepo.git"
        if (Test-Path $gitDir) {
            Write-Warning "Repository $gitDir already exists."
            return
        }
        git init --bare $gitDir
        git --git-dir=$gitDir config core.bare false
        git --git-dir=$gitDir config core.worktree "$HOME"
        git --git-dir=$gitDir config status.showUntrackedFiles no
        Write-Host "[OK] Initialized vcsh repository: $newRepo" -ForegroundColor Green
        return
    }

    $gitDir = Join-Path $vcshDir "$Repo.git"
    if (-not (Test-Path $gitDir)) {
        $altDir = Join-Path $HOME ".config\vcsh\repo.d\$Repo.git"
        if (Test-Path $altDir) {
            $gitDir = $altDir
        } else {
            Write-Error "Repository '$Repo' not found in $vcshDir. Run 'vcsh list' to inspect available repos."
            return
        }
    }

    & git --git-dir="$gitDir" --work-tree="$HOME" @GitArgs
}
