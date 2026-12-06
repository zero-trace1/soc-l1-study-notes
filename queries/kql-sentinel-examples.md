# Microsoft Sentinel (KQL) Example Queries

> Table and column names depend on the connectors enabled. Adapt them and test on your own lab data first.

**Failed logons, 10-minute buckets**
```kql
SecurityEvent
| where EventID == 4625
| summarize Failures = count() by Account, IpAddress, bin(TimeGenerated, 10m)
| where Failures > 5
| order by Failures desc
```

**Security log cleared**
```kql
SecurityEvent
| where EventID == 1102
| project TimeGenerated, Computer, Account
```

**Word spawning PowerShell (Defender for Endpoint tables)**
```kql
DeviceProcessEvents
| where InitiatingProcessFileName =~ "winword.exe" and FileName =~ "powershell.exe"
| project Timestamp, DeviceName, AccountName, ProcessCommandLine
```

**Risky sign-ins from a new country (Entra ID)**
```kql
SigninLogs
| where ResultType == 0
| summarize Countries = make_set(tostring(LocationDetails.countryOrRegion)) by UserPrincipalName
| where array_length(Countries) > 1
```
