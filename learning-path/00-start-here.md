# Start Here: How This Repo Works

Every topic is a **ladder**. Climb it in order and don't skip levels.

| Level | Name | You can... |
|---|---|---|
| 0 | Words you need | Understand the vocabulary |
| 1 | The idea | Explain the topic to a friend |
| 2 | How it works | Explain what happens behind the scenes |
| 3 | Do it (L1 skills) | Do the real job tasks |
| 4 | Advanced | Tune, hunt, automate, write detections and playbooks |

## Suggested order
1. `01-edr.md` : the guard inside each computer
2. `02-siem-and-logs.md` : the central screen that collects the logs
3. `03-alert-triage.md` : your daily job
4. `04-threat-frameworks.md` : how attacks are described
5. `05-phishing-and-email.md` : the most common attack entry
6. `06-network-analysis.md` : what moves between computers
7. `07-ids-ips-snort.md` : network alarms and rules

## The building analogy
| Real world | Security world |
|---|---|
| Building | Company network |
| Each room's door/CCTV | Endpoint / EDR |
| Diary every guard writes | Logs |
| Control room screen | SIEM |
| Alarm bell | Alert |
| First guard checking alarms | SOC L1 analyst |
| Senior guard | L2 analyst |
| Written step-by-step instructions | Playbook |

## Core words used everywhere
- **Endpoint:** any device users work on (laptop, desktop, server, phone).
- **Event:** one thing that happened (a login, a program start).
- **Log:** the recorded event.
- **Alert:** a warning raised because an event or pattern looked suspicious.
- **True positive:** a real threat. **False positive:** a harmless thing flagged by mistake.
- **IOC (Indicator of Compromise):** a clue such as a bad IP, domain or file hash.
- **TTP (Tactics, Techniques, Procedures):** how an attacker behaves.
- **Escalate:** hand a confirmed or unclear threat to a more senior analyst with notes.
- **Playbook / runbook:** written steps for handling a type of alert.
