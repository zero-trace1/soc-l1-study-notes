# Windows Event IDs for SOC L1

## Security log
| ID | Meaning | Why it matters |
|---|---|---|
| 4624 | Successful logon | Check logon type and source |
| 4625 | Failed logon | Brute force / password spraying |
| 4634 / 4647 | Logoff | Session timeline |
| 4648 | Logon with explicit credentials | Lateral movement (runas, PsExec) |
| 4672 | Special privileges assigned | Admin-level logon |
| 4688 | Process created | Command execution (needs auditing) |
| 4697 | Service installed | Persistence |
| 4698 | Scheduled task created | Persistence |
| 4720 | User account created | Backdoor accounts |
| 4732 | Member added to local group | Privilege escalation |
| 4768 / 4769 | Kerberos ticket requests | Kerberoasting, abnormal tickets |
| 4776 | NTLM authentication | Legacy auth, pass-the-hash hunting |
| 1102 | Security log cleared | Anti-forensics |

## System log
| ID | Meaning |
|---|---|
| 7045 | New service installed |
| 104 | System log cleared |

## PowerShell
| ID | Meaning |
|---|---|
| 4104 | Script block logging (see the actual script) |

## Sysmon (if deployed)
| ID | Meaning |
|---|---|
| 1 | Process creation (with hashes, parent, command line) |
| 3 | Network connection |
| 7 | Image/DLL loaded |
| 8 | CreateRemoteThread (injection) |
| 10 | Process access (e.g. lsass) |
| 11 | File created |
| 13 | Registry value set |
| 22 | DNS query |

## Logon types (inside 4624/4625)
| Type | Meaning |
|---|---|
| 2 | Interactive (at the keyboard) |
| 3 | Network (file share, etc.) |
| 4 | Batch (scheduled task) |
| 5 | Service |
| 7 | Unlock |
| 10 | RemoteInteractive (RDP) |
