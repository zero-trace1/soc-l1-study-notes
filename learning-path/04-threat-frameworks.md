# 04 : Threat Frameworks (how attacks are described)

---
## LEVEL 0 : Words you need
| Term | Simple definition |
|---|---|
| **Threat actor** | The attacker (criminal group, nation-state, insider). |
| **IOC** | A clue left behind (hash, IP, domain). |
| **TTP** | Tactics, Techniques, Procedures: how the attacker works. |
| **Tactic** | The goal (e.g. Persistence). |
| **Technique** | The method for the goal (e.g. Scheduled Task). |
| **Kill chain** | A model of attack stages in order. |
| **Hash** | File fingerprint (MD5/SHA-1/SHA-256). |
| **Fast flux** | Quickly rotating IPs behind one domain. |
| **Homograph / punycode** | Look-alike characters in a domain (e.g. a Cyrillic "a"). |
| **Threat intelligence (CTI)** | Information about attackers and their tools. |
| **YARA** | Rules that identify malware by patterns in files. |

---
## LEVEL 1 : The idea
Attackers follow steps. If you know the steps, you can notice them, name them and stop them earlier. These frameworks give everyone shared words.

---
## LEVEL 2 : How it works
### Pyramid of Pain (what hurts the attacker)
| Level (bottom to top) | Examples | Pain for attacker |
|---|---|---|
| Hash values | File hashes | Trivial (change a byte) |
| IP addresses | C2 servers | Easy |
| Domain names | Phishing/C2 domains | Simple |
| Network/host artefacts | User-agent, registry keys, file paths | Annoying |
| Tools | Malware families, frameworks | Challenging |
| TTPs | The behaviour itself | Tough |

### Lockheed Martin Cyber Kill Chain (7 stages)
Reconnaissance > Weaponisation > Delivery > Exploitation > Installation > Command & Control > Actions on Objectives.

### Unified Kill Chain (18 phases, 3 cycles)
| Cycle | Phases |
|---|---|
| **In** | Reconnaissance, Resource development, Delivery, Social engineering, Exploitation, Persistence, Defence evasion, Command & control |
| **Through** | Pivoting, Discovery, Privilege escalation, Execution, Credential access, Lateral movement |
| **Out** | Collection, Exfiltration, Impact, Objectives |
Attackers loop back; the chain isn't strictly one-way.

### MITRE ATT&CK
A catalogue of real attacker tactics and techniques with IDs (e.g. T1059 Command and Scripting Interpreter).

---
## LEVEL 3 : Do it (L1 skills)
### Map an alert to ATT&CK
Alert: Office spawns encoded PowerShell, then connects to an unknown IP.
- Delivery/social engineering: phishing doc
- Execution: PowerShell (T1059)
- Command & Control: outbound connection
This tells L2 where the attacker likely is and what they might do next (persistence, credential theft).

### Use it in your report
Add: "Observed behaviour matches Execution > PowerShell." Short, precise, helpful.

---
## LEVEL 4 : Advanced
- **Threat-informed defence:** pick the attackers likely to target your industry, list their TTPs, and make sure you can detect them.
- **Coverage heatmaps:** ATT&CK Navigator shows which techniques you detect.
- **Hunting with ATT&CK:** each technique gives a hunting idea.
- **Purple teaming:** red team (attack) and blue team (defence) test detections together.
- **Other models to read later:** Diamond Model (adversary, infrastructure, capability, victim).
- **Detection at the top of the pyramid:** write behavioural rules (see `detections/`) instead of only blocking hashes/IPs.

---
## Check yourself
1. Why is blocking a hash a weak defence on its own?
2. Name the 7 kill chain stages.
3. Tactic vs technique?
4. Map "scheduled task created by a Word macro" to ATT&CK ideas.

**Next:** `05-phishing-and-email.md`
