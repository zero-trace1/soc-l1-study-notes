# 02 : SIEM & Logs

> Ladder: Words > Idea > How it works > L1 skills > Advanced

---
## LEVEL 0 : Words you need
| Term | Simple definition |
|---|---|
| **Log** | A written record of an event ("user X logged in at 09:12"). |
| **Log source** | Where logs come from: Windows PC, Linux server, firewall, VPN, web server, cloud. |
| **Field** | One labelled piece of a log: `user`, `src_ip`, `EventID`. |
| **Parsing** | Splitting a raw log line into fields. |
| **Normalisation** | Giving the same meaning the same field name across sources (`src_ip` everywhere). |
| **Ingestion** | Getting logs into the SIEM. |
| **Agent / forwarder** | Small program on a machine that sends logs to the SIEM. |
| **Syslog** | A standard way for devices to send logs over the network. |
| **Index** | Where the SIEM stores searchable data. |
| **Query** | A search you write (SPL in Splunk, KQL in Sentinel). |
| **Correlation** | Linking events from different sources into one story. |
| **Detection rule** | A condition on log fields that triggers an alert. |
| **Dashboard** | A visual summary of key data. |
| **Retention** | How long logs are kept. |
| **UTC** | The standard time zone. Use it so timelines match. |
| **SIEM** | Security Information and Event Management: collects, normalises, correlates and alerts on logs. |

---
## LEVEL 1 : The idea
Every device keeps its own diary. Reading hundreds of diaries one by one is impossible. A **SIEM** gathers all diaries in one place, makes them readable in the same format, lets you search them, and shouts when a pattern looks bad.

Example: one failed login is boring. 50 failed logins in a minute followed by a success is an attack. A SIEM connects those dots.

---
## LEVEL 2 : How it works
### Log families
- **Host logs:** what happened on a machine (logons, processes, files, PowerShell).
- **Network logs:** what travelled between machines (firewall, VPN, proxy, DNS, IDS).

### Ingestion methods
1. Agent/forwarder on the device
2. Syslog to a collector
3. Manual upload (offline/historical data)
4. A listening port on the SIEM

### The pipeline
```
Device creates log > collected > parsed into fields > normalised > stored/indexed > rules run > alert
```

### Common SIEMs
Splunk, Elastic (ELK), Microsoft Sentinel, IBM QRadar.

### Useful Linux logs
`/var/log/auth.log` or `/var/log/secure` (logins, sudo, SSH), `/var/log/syslog` or `messages`, `/var/log/cron`, `/var/log/kern.log`, `/var/log/apache2/` or `/var/log/httpd/` (web).

### Example rules
- 5 failed logins in 10 seconds
- Success after many failures
- Event log cleared (Event ID **1102** Security / **104** System)
- Process creation (4688) where the process is `whoami.exe`

---
## LEVEL 3 : Do it (L1 skills)
1. **Open the alert** and see which rule fired and which conditions matched.
2. **Search around the event:** same user, same host, same IP, 15-30 minutes before and after.
3. **Check different log sources** for the same IP/user (VPN, firewall, endpoint).
4. **Verify parsing:** are the fields filled? Empty fields mean the rule may miss events.
5. **Decide** true/false positive and write it up.

### Starter searches (adapt field names)
- Failed logons: `index=wineventlog EventCode=4625 | stats count by Account_Name, Source_Network_Address`
- Log cleared: `index=wineventlog (EventCode=1102 OR EventCode=104)`
More in `queries/`.

### What to report to the SOC engineer
Logs stopped arriving, wrong time zone, missing fields, a source that suddenly gets very noisy.

---
## LEVEL 4 : Advanced
### 4.1 Use-case development
A **use case** is a complete detection idea: *threat > data needed > rule logic > expected false positives > response steps*.
Example: "Detect password spraying: many different accounts failing from one IP within 10 minutes. Data: 4625 / VPN logs. Rule: distinct accounts > 10. False positives: shared NAT/office IPs. Response: block IP, check for any success."

### 4.2 Correlation rules
Chain conditions across sources: *VPN login from new country AND within 1 hour access to finance share AND large download*.

### 4.3 Enrichment
Automatically add context to alerts: asset owner, criticality, user department, IP reputation, geolocation, threat-intel matches.

### 4.4 Tuning and noise control
- Thresholds, allow-lists for known scanners, time-of-day conditions
- Track false-positive rate per rule
- Never disable a noisy rule without replacing the detection

### 4.5 Log-source health monitoring
Alert when a critical source (domain controller, firewall) goes quiet. A silent source can mean an attacker disabled logging.

### 4.6 Coverage mapping
Map rules to MITRE ATT&CK to find gaps (e.g. lots of Execution detections but nothing for Credential Access).

### 4.7 Data models and UEBA
Data models standardise fields for fast searching. **UEBA** (user and entity behaviour analytics) scores unusual behaviour against each user's normal.

### 4.8 Retention and cost
More data means more cost, so decide what to keep (hot searchable vs cold archive) per compliance needs.

### 4.9 SOAR integration
Alerts trigger automated enrichment and ticket creation. See the playbook in `01-edr.md` (4.6).

---
## Check yourself
1. What's the difference between parsing and normalisation?
2. Why does a silent log source matter?
3. Write the logic (in words) for a "success after failures" rule.
4. What is a use case, and what parts does it have?
5. Why is UTC important?

**Next:** `03-alert-triage.md`
