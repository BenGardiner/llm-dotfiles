<#
.SYNOPSIS
    Gate runner for the powershell-script-testing skill: parse + lint
    a .ps1 file (or every .ps1 under a directory), and run Pester
    tests when a matching .Tests.ps1 file exists.

.DESCRIPTION
    Gate 1 (parse) uses the PowerShell parser and executes nothing.
    Gate 2 (lint) uses PSScriptAnalyzer with the skill's pinned
    settings file. Gate 3 (unit) runs Invoke-Pester for each
    <name>.Tests.ps1 found next to a gated script. Exit code is 0
    only when there are no parse errors, no analyzer Error findings,
    and no failing tests. Warning findings are reported and counted
    but do not by themselves fail the run; the delivery report must
    disposition each one (see SKILL.md).

.PARAMETER Path
    A .ps1 file or a directory containing .ps1 files (searched
    recursively).

.PARAMETER Settings
    PSScriptAnalyzer settings file. Defaults to the skill's
    PSScriptAnalyzer.psd1 next to this script's parent directory.
#>
[CmdletBinding()]
param(
    [Parameter(Mandatory = $true)]
    [string]$Path,

    [string]$Settings
)

$ErrorActionPreference = 'Stop'

if ([string]::IsNullOrWhiteSpace($Settings)) {
    $Settings = Join-Path (Split-Path $PSScriptRoot -Parent) 'PSScriptAnalyzer.psd1'
}

if (Test-Path -LiteralPath $Path -PathType Container) {
    $scripts = Get-ChildItem -LiteralPath $Path -Filter '*.ps1' -Recurse -File |
        Where-Object { $_.Name -notlike '*.Tests.ps1' }
} else {
    $scripts = @(Get-Item -LiteralPath $Path)
}

$parseErrors = 0
$lintErrors = 0
$lintWarnings = 0
$testsFailed = 0
$testsRun = 0

foreach ($script in $scripts) {
    $fullPath = $script.FullName
    Write-Output ("SCRIPT {0}" -f $fullPath)

    $tokens = $null
    $errors = $null
    [void][System.Management.Automation.Language.Parser]::ParseFile($fullPath, [ref]$tokens, [ref]$errors)
    $parseErrors += $errors.Count
    Write-Output ("  PARSE errors={0}" -f $errors.Count)
    foreach ($parseError in $errors) {
        Write-Output ("    {0}" -f $parseError.Message)
    }

    $findings = Invoke-ScriptAnalyzer -Path $fullPath -Settings $Settings
    $errorFindings = @($findings | Where-Object { $_.Severity -eq 'Error' })
    $warningFindings = @($findings | Where-Object { $_.Severity -eq 'Warning' })
    $lintErrors += $errorFindings.Count
    $lintWarnings += $warningFindings.Count
    Write-Output ("  LINT errors={0} warnings={1}" -f $errorFindings.Count, $warningFindings.Count)
    foreach ($finding in $errorFindings) {
        Write-Output ("    ERROR {0} L{1}: {2}" -f $finding.RuleName, $finding.Line, $finding.Message)
    }

    $testPath = Join-Path $script.DirectoryName ($script.BaseName + '.Tests.ps1')
    if (Test-Path -LiteralPath $testPath) {
        $testsRun += 1
        $result = Invoke-Pester -Path $testPath -PassThru -Output Normal
        $testsFailed += $result.FailedCount
        Write-Output ("  PESTER passed={0} failed={1} skipped={2}" -f $result.PassedCount, $result.FailedCount, $result.SkippedCount)
    } else {
        Write-Output '  PESTER no .Tests.ps1 (unit gate not applicable)'
    }
}

Write-Output ("SUMMARY scripts={0} parseErrors={1} lintErrors={2} lintWarnings={3} testSuites={4} testsFailed={5}" -f $scripts.Count, $parseErrors, $lintErrors, $lintWarnings, $testsRun, $testsFailed)

if ($parseErrors -gt 0 -or $lintErrors -gt 0 -or $testsFailed -gt 0) {
    exit 1
}
exit 0
