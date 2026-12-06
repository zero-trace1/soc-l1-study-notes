<#
.SYNOPSIS
  Read-only process triage for a Windows LAB machine.
.DESCRIPTION
  Lists running processes with parent, path and command line, and flags simple oddities.
  Makes no changes to the system. Run in PowerShell. Some fields need Administrator rights.
#>

$coreNames = 'smss','csrss','wininit','services','lsass','winlogon','svchost'
$procs = Get-CimInstance Win32_Process
$byId  = @{}
foreach ($p in $procs) { $byId[$p.ProcessId] = $p }

$results = foreach ($p in $procs) {
    $parent = $byId[[int]$p.ParentProcessId]
    $name   = $p.Name
    $base   = [IO.Path]::GetFileNameWithoutExtension($name).ToLower()
    $flags  = @()

    if ($coreNames -contains $base -and $p.ExecutablePath -and
        $p.ExecutablePath -notlike "$env:SystemRoot\System32\*") {
        $flags += 'CORE-NAME-WRONG-PATH'
    }
    if ($p.CommandLine -match '(?i)\-enc|\-encodedcommand|FromBase64String') {
        $flags += 'ENCODED-COMMAND'
    }
    if ($p.ExecutablePath -match '(?i)\\(Temp|Downloads|AppData)\\') {
        $flags += 'USER-WRITABLE-PATH'
    }
    if ($parent -and $parent.Name -match '(?i)winword|excel|powerpnt|outlook' -and
        $name -match '(?i)powershell|pwsh|cmd|wscript|cscript') {
        $flags += 'OFFICE-SPAWNED-SCRIPT'
    }

    [pscustomobject]@{
        PID     = $p.ProcessId
        Name    = $name
        Parent  = if ($parent) { $parent.Name } else { '(none/exited)' }
        Path    = $p.ExecutablePath
        Flags   = ($flags -join ',')
        Command = $p.CommandLine
    }
}

$results | Where-Object { $_.Flags } | Format-Table -AutoSize -Wrap
Write-Host "`nTotal processes: $($results.Count). Flagged: $(($results | Where-Object Flags).Count)"
# Full list: $results | Export-Csv .\process_triage.csv -NoTypeInformation
