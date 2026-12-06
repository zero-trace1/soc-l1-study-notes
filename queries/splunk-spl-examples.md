# Splunk (SPL) Example Searches

> Field and index names differ per environment. Adapt them and test on your own lab data first.

**Failed logons by user and source (possible brute force)**
```spl
index=wineventlog EventCode=4625
| stats count by Account_Name, Source_Network_Address
| where count > 5
| sort - count
```

**Successful logon after repeated failures**
```spl
index=wineventlog (EventCode=4624 OR EventCode=4625)
| stats count(eval(EventCode=4625)) as failures count(eval(EventCode=4624)) as successes by Account_Name, Source_Network_Address
| where failures >= 5 AND successes >= 1
```

**Event log cleared**
```spl
index=wineventlog (EventCode=1102 OR EventCode=104)
| table _time host Account_Name EventCode
```

**`whoami` executed (process-creation auditing on)**
```spl
index=wineventlog EventCode=4688 New_Process_Name="*\\whoami.exe"
| table _time host Account_Name New_Process_Name Process_Command_Line
```

**Office app spawning PowerShell (Sysmon)**
```spl
index=sysmon EventCode=1 (ParentImage="*\\winword.exe" OR ParentImage="*\\excel.exe") Image="*\\powershell.exe"
| table _time host User ParentImage Image CommandLine
```

**Many DNS queries to one domain (tunnelling hint)**
```spl
index=dns
| rex field=query "(?<sub>[^.]+)\.(?<domain>[^.]+\.[^.]+)$"
| stats dc(sub) as unique_subdomains count by src_ip, domain
| where unique_subdomains > 100
```
