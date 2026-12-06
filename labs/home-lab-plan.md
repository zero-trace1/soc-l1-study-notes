# Home Lab Plan

Goal: get hands-on with a SIEM and generate realistic alerts of my own.

## Setup ideas (free)
- **Virtualisation:** VirtualBox or VMware Workstation Player
- **Windows 10/11 evaluation VM** + **Sysmon** (SwiftOnSecurity config as a starting point)
- **Ubuntu VM** as a target and log source
- **SIEM:** Splunk Free/trial, Elastic Stack, or Microsoft Sentinel free trial
- **Attacker VM (optional):** Kali, only inside an isolated lab network

## Exercises
1. Ship Windows event logs + Sysmon to the SIEM; confirm parsing.
2. Create a rule for 5+ failed logons (4625) in 10 minutes.
3. Detect `whoami` / `net user` execution (4688 or Sysmon 1).
4. Simulate a failed-then-successful logon and triage the alert.
5. Detect Office spawning PowerShell using a harmless test document.
6. Run an internal port scan (nmap) against a lab VM and spot it in firewall/Snort logs.
7. Write an alert report for each exercise using the template.

## Rules
- Keep the lab isolated from your home network where possible.
- Never test on systems you don't own.
- Record what you did and what you learned in `labs/progress.md`.
