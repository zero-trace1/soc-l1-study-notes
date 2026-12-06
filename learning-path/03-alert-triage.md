# 03 : Alert Triage (the core L1 job)

---
## LEVEL 0 : Words you need
| Term | Simple definition |
|---|---|
| **Triage** | Quickly sorting and judging alerts: real? how urgent? |
| **Alert severity** | Urgency: low, medium, high, critical. |
| **Status** | New, In Progress, Closed. |
| **Verdict** | True positive or false positive. |
| **Assignee** | The analyst who owns the alert. |
| **Enrichment** | Adding context (IP reputation, asset owner, user info). |
| **Escalation** | Passing the case up (to L2/L3/IR) with notes. |
| **Ticket** | The record of the alert/case in a ticketing tool (Jira, TheHive, ServiceNow). |
| **SLA** | Time target to respond/resolve. |
| **Playbook / runbook** | Step-by-step instructions for a type of alert. |
| **Incident** | A confirmed security event that needs a response (one or more alerts). |
| **IOC** | Evidence such as IP, domain, hash. |
| **MTTD / MTTR** | Mean time to detect / respond. |
| **Alert fatigue** | Being worn out by too many (mostly false) alerts. |

---
## LEVEL 1 : The idea
You are the first guard. Alarms ring; you check each one. Most are harmless. A few are real, and missing those is the failure that matters. Your value is judging accurately and explaining clearly.

**Roles:** L1 (triage) > L2 (deep analysis/response) > L3/IR (complex incidents) > SOC manager. A SOC engineer maintains tools and rules.

---
## LEVEL 2 : How it works
### Event to alert
Event > logged > sent to SIEM/EDR > rule matches > alert > analyst.

### Alert anatomy
Alert time (usually after the event time), name, severity, status, verdict, assignee, description, fields (host, user, command line, IP).

### Which alert first?
1. Only new, unassigned alerts
2. Highest severity first
3. Oldest first among equals

### Steps
Take ownership > understand > investigate > decide > document > close/escalate.

---
## LEVEL 3 : Do it (L1 skills)
### Investigation questions (the 5 Ws)
- **Who** is involved (user/host)?
- **What** happened exactly?
- **When** (UTC), and what happened before/after?
- **Where** (host, IP, URL)?
- **Why** is it malicious or not (your evidence)?

### Report template
`templates/alert-report-template.md` and the example `templates/sample-alert-report.md`.

### Judgment situations
| Situation | What to do |
|---|---|
| Critical alert, L2 silent for 30 min | Use the escalation list (L2, L3, manager) |
| Suspected compromised chat account | Verify by phone, not through that chat |
| Alert flood | Follow priority order, warn L2 |
| You realise you misclassified an alert | Tell L2 immediately |
| Logs unparsed | Investigate what you can, report to SOC engineer |

Quick guide: `cheatsheets/triage-checklist.md`.

---
## LEVEL 4 : Advanced
### 4.1 Risk-based prioritisation
Severity alone isn't enough. Combine: **alert severity + asset criticality + user privilege + threat-intel confidence + exposure** (internet-facing?).

### 4.2 Severity matrix example
| | Low-value asset | Critical asset |
|---|---|---|
| Low confidence | Low | Medium |
| High confidence | Medium | Critical |

### 4.3 Good escalation notes (SBAR style)
- **Situation:** what is happening now
- **Background:** relevant context
- **Assessment:** your verdict and evidence
- **Recommendation:** what you suggest (isolate, reset password, block IP)

### 4.4 Shift handover
Write: open alerts and their state, anything waiting for others, trends seen, tool problems.

### 4.5 Metrics managers watch
MTTD, MTTR, alert volume, false-positive rate, escalation quality, SLA compliance. Fast and *accurate* beats fast and sloppy.

### 4.6 Reducing alert fatigue
Suggest tuning with evidence (counts, examples) rather than just closing the same false positive repeatedly.

### 4.7 Automation
SOAR auto-enrichment (IP/hash lookups, user lookup) saves minutes per alert. Know what the automation did, and don't trust it blindly.

### 4.8 Alert vs incident
Several related alerts can become one incident with its own lifecycle: detection > containment > eradication > recovery > lessons learned.

---
## Check yourself
1. Why does the oldest alert come first?
2. What's in the 5 Ws, and which is most important?
3. Why is a critical asset's low-severity alert sometimes more urgent?
4. Write an SBAR escalation for the sample alert in `templates/`.
5. What should you do if you realise you closed a real alert by mistake?

**Next:** `04-threat-frameworks.md`
