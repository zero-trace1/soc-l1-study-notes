# 01 : EDR (Endpoint Detection & Response)

> Ladder: Words > Idea > How it works > L1 skills > Advanced

---
## LEVEL 0 : Words you need

| Term | Simple definition |
|---|---|
| **Endpoint** | A device a person or service uses: laptop, desktop, server, phone. Attackers usually enter through endpoints. |
| **Agent / sensor** | A small program installed on the endpoint. It watches activity and reports to the EDR server. |
| **Console** | The web dashboard where analysts see alerts and take actions. |
| **Telemetry** | The stream of data the agent collects about what the endpoint is doing (programs started, files changed, network connections). Think "CCTV footage". |
| **Process** | A running program. |
| **Parent / child process** | If program A starts program B, A is the parent and B is the child. Example: Word (parent) starting PowerShell (child). |
| **Process tree** | The family tree of parents and children. |
| **Command line** | The exact text used to start a program, including options. Attackers hide a lot here. |
| **Hash** | A fingerprint of a file (e.g. SHA-256). Same file = same hash. |
| **Signature** | A known pattern (often a hash) of a known bad file. |
| **Malware** | Malicious software: virus, trojan, ransomware, spyware. |
| **Antivirus (AV)** | Mostly compares files to a list of known bad signatures. |
| **EDR** | A tool that records endpoint behaviour, detects suspicious activity and lets you respond. |
| **XDR** | EDR extended to also include email, network, cloud, identity data. |
| **MDR** | A service where an outside team runs detection and response for you. |
| **Persistence** | A trick that makes malware survive a reboot (new service, scheduled task, registry run key). |
| **Lateral movement** | Attacker moving from one machine to others inside the network. |
| **C2 (Command & Control)** | The attacker's remote channel to control a compromised machine. |
| **Fileless attack** | An attack that runs mostly in memory or through built-in tools, leaving few files. |
| **LOLBins** | "Living off the land binaries": legitimate Windows tools abused by attackers (PowerShell, certutil, mshta, rundll32...). |
| **Process injection** | Hiding malicious code inside another, legitimate process. |
| **Obfuscation** | Making a script or command hard to read (encoding, junk characters). |
| **Isolation (containment)** | Cutting the endpoint off from the network except the EDR console. |
| **Quarantine** | Moving a malicious file to a locked safe area. |
| **Forensics** | Collecting and studying evidence (memory, logs, files) to understand what happened. |

---
## LEVEL 1 : The idea

**Antivirus is like a guard with a book of wanted-criminal photos.** If the criminal is in the book, he's caught. A new criminal, or a known one in disguise, walks in.

**EDR is like CCTV plus a trained guard in every room.** It doesn't only ask "is this file on the list?" It asks "is this *behaviour* normal?" A Word document that starts PowerShell, downloads a file and connects to an unknown server looks suspicious even if every single file is "clean".

EDR does three jobs:
1. **Record** what happens on every endpoint (telemetry).
2. **Detect** suspicious behaviour.
3. **Respond** by isolating the machine, stopping a program, collecting evidence.

---
## LEVEL 2 : How it works

### The flow
```
Endpoint (agent) -> telemetry -> EDR cloud/server -> detection engines -> alert -> analyst -> response
```

### What telemetry contains
| Telemetry | Example | Why useful |
|---|---|---|
| Process creation | `winword.exe` started `powershell.exe` | Shows execution chains |
| Command lines | `powershell -enc JAB...` | Reveals the real action |
| Network connections | `svchost.exe` > 203.0.113.9:443 | C2, exfiltration, lateral movement |
| File activity | `invoice.exe` written to `Downloads` | Dropped malware, ransomware |
| Registry changes | New `Run` key | Persistence |
| Module/DLL loads | Unsigned DLL loaded by a trusted program | Injection / sideloading |
| Logons | New admin logon from another host | Lateral movement |

### Detection methods
1. **Signature/IOC match:** file hash, IP or domain is on a known-bad list. Fast, but only catches known threats.
2. **Behavioural:** the actions look malicious (e.g. a process dumping credentials from `lsass.exe`).
3. **Anomaly-based:** differs from the usual baseline for this host/user. Finds unknown things, but can give false positives.
4. **Machine learning:** models score files and behaviour chains.
5. **MITRE ATT&CK tagging:** each detection is labelled with a tactic and technique so you know which attack stage it is.

### EDR vs AV: one attack, step by step
| Step | AV | EDR |
|---|---|---|
| User opens phishing Word doc | Nothing (Word is legit) | Logs it |
| Macro starts PowerShell | Often missed | Flags Word > PowerShell |
| PowerShell downloads payload | May miss if unknown | Logs download + command |
| Code injected into `svchost.exe` | Often invisible | Flags injection |
| Connects to attacker server | Not its job | Flags unusual outbound connection |

### Response actions
| Action | When | Careful about |
|---|---|---|
| Isolate host | Active compromise or spreading | Isolating a critical server can stop the business |
| Kill process | One bad process | Don't kill a legitimate process by mistake |
| Quarantine file | Confirmed malicious file | Keep it for analysis; restore if false positive |
| Collect files/memory/logs | Forensics | Needs correct permission |
| Remote shell (live response) | Built-in actions not enough | Usually restricted; log everything you do |

---
## LEVEL 3 : Do it (what an L1 actually does)

### Reading an EDR alert: step by step
1. **Read the alert title and severity.** What behaviour was detected?
2. **Note the basics:** host, user, time (UTC), file/process name, hash.
3. **Open the process tree.** Who started the suspicious process? What did it start?
4. **Read the command line.** Encoded? Long? Downloading something?
5. **Check network and file activity** under that process.
6. **Check reputation:** hash in VirusTotal, IP/domain in AbuseIPDB/URLScan.
7. **Check context:** is this user/host expected to do this? (IT admin tool vs finance laptop.) Ask the asset owner if unsure.
8. **Look before and after:** other alerts on the same host in the last day?
9. **Decide:** true positive, false positive, or needs more info.
10. **Act and document:** escalate with a clean report, or close with reasoning.

### Worked example (fictional)
Alert: *Suspicious PowerShell spawned by Office*
```
explorer.exe
 └─ winword.exe  (Invoice_March.docm)
     └─ powershell.exe -nop -w hidden -enc SQBFAFgA...
         └─ connects to 203.0.113.9:443
```
Reading it:
- Word starting PowerShell is rare for normal users.
- `-nop -w hidden -enc` means no profile, hidden window and an encoded command. This is typical of malware.
- PowerShell then connects out to an unknown IP.
- **Verdict: true positive.** **Action:** isolate the host, escalate to L2 with the process tree, command line, hash and IP, and tell the user not to use the machine.

### Common false positives
- IT software deployment tools running scripts
- Backup or monitoring agents making odd connections
- Legitimate Office macros used by finance/HR teams
- Security tools scanning each other

*Rule of thumb: don't close because it "looks like IT". Verify with the asset owner or the change calendar.*

### Mistakes beginners make
- Looking only at the file name, not the parent and command line
- Isolating a server without telling anyone
- Closing alerts without writing why
- Ignoring "low" alerts that appear in a chain on the same host

### Practice
Use `cheatsheets/windows-process-baseline.md` to spot abnormal parent-child pairs, and write a report with `templates/alert-report-template.md`.

---
## LEVEL 4 : Advanced

### 4.1 IOC vs IOA
- **IOC** (Indicator of Compromise): evidence something already happened (a hash, an IP). Easy to change.
- **IOA** (Indicator of Attack): the *behaviour* in progress (Word spawning PowerShell with an encoded command). Harder for attackers to change. This is behavioural detection.

### 4.2 Common behavioural patterns to know
| Behaviour | What it suggests | ATT&CK idea |
|---|---|---|
| Office app > script engine | Malicious macro | Execution (Command & Scripting Interpreter) |
| Process reading `lsass.exe` memory | Credential dumping | Credential Access |
| `CreateRemoteThread` into another process | Process injection | Defense Evasion / Privilege Escalation |
| New service or scheduled task from odd location | Persistence | Persistence |
| `certutil`/`bitsadmin` downloading a file | LOLBin download | Command & Control / Ingress Tool Transfer |
| Shadow copy deletion (`vssadmin delete shadows`) | Ransomware prep | Impact |
| Security tool or logging disabled | Defense evasion | Defense Evasion |
| Same account logging in on many hosts quickly | Lateral movement | Lateral Movement |

### 4.3 Writing a detection (Sigma example)
Sigma is a vendor-neutral format for detection rules that can be converted to Splunk, KQL, and others.
```yaml
title: Office Application Spawning Script Interpreter
status: experimental
description: Office app starting PowerShell, cmd or script hosts (possible malicious macro)
logsource:
  category: process_creation
  product: windows
detection:
  selection:
    ParentImage|endswith:
      - '\winword.exe'
      - '\excel.exe'
      - '\powerpnt.exe'
      - '\outlook.exe'
    Image|endswith:
      - '\powershell.exe'
      - '\pwsh.exe'
      - '\cmd.exe'
      - '\wscript.exe'
      - '\cscript.exe'
  condition: selection
falsepositives:
  - Legitimate macros or add-ins used by the business
level: high
tags:
  - attack.execution
  - attack.t1059
```
Also saved as `detections/office-spawns-script.yml`.

### 4.4 Tuning (reducing false positives)
- Add **narrow** exclusions (specific path + parent + signer), never broad ones like "ignore all PowerShell".
- Document why each exclusion exists and who approved it.
- Review exclusions regularly, because attackers study them.

### 4.5 Threat hunting with EDR
Hunting = looking for threats **without** an alert. Method:
1. Start with a hypothesis: *"An attacker may be using encoded PowerShell on our servers."*
2. Search telemetry (e.g. command lines containing `-enc`, `FromBase64String`).
3. Separate normal from odd (baseline).
4. Escalate findings, then turn good hunts into permanent detections.

Example KQL (Defender for Endpoint):
```kql
DeviceProcessEvents
| where FileName =~ "powershell.exe"
| where ProcessCommandLine has_any ("-enc", "-EncodedCommand", "FromBase64String")
| summarize count() by DeviceName, AccountName, ProcessCommandLine
| order by count_ desc
```

### 4.6 Playbook: EDR malware alert (example)
```
TRIGGER: EDR alert "Malicious file / suspicious behaviour" on endpoint
1. Assign alert, set In Progress.
2. Collect: host, user, time, process tree, command line, file hash, network IPs.
3. Enrich: hash > VirusTotal; IP/domain > AbuseIPDB / URLScan.
4. Check scope: search hash/IP across all endpoints (other hosts affected?).
5. Decision:
   - Benign / authorised tool > close as False Positive with reason, suggest tuning.
   - Malicious or unclear > go to step 6.
6. Contain: isolate host (critical servers: get approval first).
7. Notify: L2/IR lead, asset owner, user (by phone if account may be compromised).
8. Preserve evidence: process tree screenshot, hash, memory/triage package if permitted.
9. Document: timeline, IOCs, actions taken.
10. Handover/close per policy; recommend rule tuning or blocking IOCs.
```

### 4.6b Automation (SOAR)
SOAR tools run playbooks automatically: auto-enrich hashes/IPs, create tickets, post to chat, even isolate a host after approval. L1s often use SOAR output, so know what each step does.

### 4.7 Scripts that help (read-only and safe)
- `scripts/process_triage.ps1`: lists processes with parent, path and command line, and flags suspicious ones on a Windows lab VM.
- `scripts/hash_lookup.py`: looks up SHA-256 hashes on VirusTotal (needs your own free API key).

### 4.8 Limits and attacks on EDR
EDR is not perfect: attackers may disable the agent, use signed tools, run in memory, or find unmonitored hosts. Always check **coverage** (does every endpoint have a working agent?) and **health** (is it reporting?).

---
## Check yourself
1. In your own words: what is telemetry?
2. Why is *Word > PowerShell* suspicious but *explorer.exe > chrome.exe* normal?
3. Difference between an IOC and an IOA?
4. Name three response actions and one risk of each.
5. Why can a broad exclusion be dangerous?
6. What would your first three steps be on an alert for `rundll32.exe` making an outbound connection?

**Next:** `02-siem-and-logs.md`
