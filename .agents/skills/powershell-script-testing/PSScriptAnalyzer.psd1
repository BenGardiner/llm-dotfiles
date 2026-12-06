@{
    # PSScriptAnalyzer settings for powershell-script-testing.
    # Fail the gate on Error findings; Warning findings must be
    # dispositioned (fixed or suppressed with a reason) in the report.
    Severity = @('Error', 'Warning')

    # Interactive diagnostic scripts must talk to the user on the
    # console; Write-Host is the deliberate choice there. For
    # non-interactive scripts, prefer Write-Output / Write-Information
    # and do not carry this exclusion over without saying so.
    ExcludeRules = @('PSAvoidUsingWriteHost')
}
