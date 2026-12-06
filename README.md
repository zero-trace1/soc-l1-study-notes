# SOC L1 Study Notes

Beginner-to-advanced study notes for an entry-level **SOC Analyst (L1)** role. Every topic is a ladder: **Words > Idea > How it works > L1 skills > Advanced** (detections, playbooks, scripts).

> **Credit:** Topics follow the SOC Level 1 learning path on [TryHackMe](https://tryhackme.com). This repo is **not affiliated** with TryHackMe. It contains no room answers, flags, lab credentials or copied course text. Do the rooms yourself for the exercises.

## Start here
1. [`learning-path/00-start-here.md`](learning-path/00-start-here.md)
2. Follow the numbered files in [`learning-path/`](learning-path/)

| # | Topic | Covers |
|---|---|---|
| 01 | [EDR](learning-path/01-edr.md) | Endpoints, telemetry, behavioural detection, Sigma, playbooks, scripts |
| 02 | [SIEM & Logs](learning-path/02-siem-and-logs.md) | Log sources, parsing, rules, use cases, tuning |
| 03 | [Alert Triage](learning-path/03-alert-triage.md) | Daily L1 workflow, reports, prioritisation, metrics |
| 04 | [Threat Frameworks](learning-path/04-threat-frameworks.md) | Pyramid of Pain, kill chains, ATT&CK |
| 05 | [Phishing & Email](learning-path/05-phishing-and-email.md) | Headers, authentication, BEC, playbook |
| 06 | [Network Analysis](learning-path/06-network-analysis.md) | Logs, scans, DNS tunnelling, beaconing |
| 07 | [IDS/IPS & Snort](learning-path/07-ids-ips-snort.md) | Rules, tuning, playbook |

## Extras
- [`cheatsheets/`](cheatsheets/): Event IDs, process baseline, triage checklist, IOC lookup
- [`queries/`](queries/): example Splunk (SPL) and Sentinel (KQL) searches
- [`detections/`](detections/): Sigma rule(s)
- [`scripts/`](scripts/): PowerShell and Python helpers (read-only, for lab use)
- [`templates/`](templates/): alert report template and a fictional sample
- [`labs/`](labs/): home-lab plan and honest progress tracker

## Notes
Work in progress. Queries and scripts are examples to adapt and test in your own lab, not production tools.

## License
MIT, see [LICENSE](LICENSE).
