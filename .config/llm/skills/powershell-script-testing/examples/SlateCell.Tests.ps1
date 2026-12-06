BeforeAll {
    # Example pattern from the powershell-script-testing skill.
    # Get-RecordedSlate stands in for a Windows-only read (registry,
    # G-Helper log, CIM query). On Linux it must be mocked; the test
    # proves the comparison logic, not the Windows read.
    function Get-SlatePrediction { param([string]$Folio)
        if ($Folio -eq 'Detached') { return 0 } else { return 1 }
    }
    function Get-RecordedSlate { param([string]$Folio)
        throw 'Windows-only read, must be mocked'
    }
    function Test-SlateCell { param([string]$Folio)
        $recorded = Get-RecordedSlate -Folio $Folio
        $predicted = Get-SlatePrediction -Folio $Folio
        return ($recorded -eq $predicted)
    }
}
Describe 'Parser gate' {
    It 'script under test parses with zero errors' {
        $tokens = $null; $errors = $null
        [void][System.Management.Automation.Language.Parser]::ParseFile(
            "$PSScriptRoot/../scripts/Invoke-PsScriptGates.ps1",
            [ref]$tokens, [ref]$errors)
        $errors.Count | Should -Be 0
    }
}
Describe 'Mocked Windows-surface logic' {
    It 'flags a detached folio whose recorded slate disagrees' {
        Mock Get-RecordedSlate { return 1 }
        Test-SlateCell -Folio 'Detached' | Should -Be $false
        Should -Invoke Get-RecordedSlate -Exactly 1
    }
    It 'passes a detached folio whose recorded slate agrees' {
        Mock Get-RecordedSlate { return 0 }
        Test-SlateCell -Folio 'Detached' | Should -Be $true
    }
}
