# Alert Triage Checklist (1 page)

**1. Pick** : new, unassigned > highest severity > oldest.
**2. Own it** : assign to yourself, set *In Progress*.
**3. Understand the alert**
- [ ] What rule fired and why?
- [ ] Who/what is affected (user, host, IP, app)?
- [ ] Alert time vs event time

**4. Investigate**
- [ ] Look 15-30 min before and after the event
- [ ] Same user/host/IP in other logs?
- [ ] Check IOCs in threat intel (VirusTotal, AbuseIPDB, URLScan)
- [ ] Is this normal for this asset? (baseline, asset owner)
- [ ] Anything similar on other hosts?

**5. Decide** : True positive / False positive / Needs more info.

**6. Act**
- True positive: escalate to L2 with report, contain if in your playbook (isolate host, block IP).
- False positive: close with reasoning, suggest tuning.

**7. Document** : the 5 Ws, timeline, evidence, reason for verdict.

**Never:** skip an alert because it looks boring, contact a possibly compromised user via the compromised channel, or close without a comment.
