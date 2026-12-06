# 07 : IDS / IPS & Snort

---
## LEVEL 0 : Words you need
| Term | Simple definition |
|---|---|
| **IDS** | Intrusion Detection System: watches traffic and **alerts**. |
| **IPS** | Intrusion Prevention System: watches and **blocks**. |
| **Inline** | Sitting directly in the traffic path (needed to block). |
| **Passive / TAP / SPAN** | A copy of traffic sent to a sensor, so it can alert but not block. |
| **Signature** | A pattern that identifies known bad traffic. |
| **Rule** | The written definition of what to match and what to do. |
| **Sensor** | The device/software that inspects traffic. |
| **NIDS / HIDS** | Network-based / host-based detection. |
| **NIPS / HIPS** | Network-based / host-based prevention. |
| **NBA** | Network Behaviour Analysis: learns normal, flags unusual. |
| **PCAP** | Captured packets file. |
| **False positive / negative** | Harmless flagged / attack missed. |
| **Baseline** | What "normal" looks like. |

---
## LEVEL 1 : The idea
An IDS is a security camera that rings a bell. An IPS is a camera connected to the door lock. Both read network traffic against rules. **Snort** is a popular open-source tool that does this.

---
## LEVEL 2 : How it works
### Types
| Type | Covers | Action |
|---|---|---|
| NIDS | Network segment | Alert |
| HIDS | One host | Alert |
| NIPS | Network segment | Block |
| HIPS | One host | Block |
| WIPS | Wireless | Block |
| NBA | Network, behaviour | Block/alert on anomalies |

### Detection techniques
- **Signature-based:** exact known patterns; reliable for known threats, blind to new.
- **Behaviour-based:** deviations from normal; finds new threats, more false positives; needs a clean training period.
- **Policy-based:** breaks of configured policy.

### Snort modes
| Mode | Purpose | Example |
|---|---|---|
| Sniffer | Show packets | `snort -v`, `snort -dev` |
| Logger | Save packets | `snort -dev -l ./log` |
| IDS/IPS | Match rules | `snort -c /etc/snort/snort.conf -A console` |

Handy flags: `-v` headers, `-d` data, `-e` link layer, `-l` log folder, `-K ASCII` ASCII logs, `-r` read a pcap/log, `-n` stop after N packets, `-c` config file, `-T` test config, `-A` alert style.

---
## LEVEL 3 : Do it (L1 skills)
### Reading a Snort alert
Typical fields: timestamp, rule message, SID (rule ID), classification, priority, protocol, source IP:port > destination IP:port. Ask: is the source external or internal, is the destination a critical asset, and did the traffic succeed (any response, other logs)?

### Rule anatomy
```
alert tcp any any -> any 80 (msg:"Example HTTP traffic"; sid:1000001; rev:1;)
```
| Part | Meaning |
|---|---|
| `alert` | Action |
| `tcp` | Protocol |
| `any any` | Source IP, port |
| `->` | Direction |
| `any 80` | Destination IP, port |
| `(...)` | Options: message, ID, revision, patterns |

### Practice
1. Run Snort in sniffer mode on a pcap: `snort -r sample.pcap -v -n 20`
2. Write a rule that alerts on a test string in the payload.
3. Test the config: `snort -T -c snort.conf`
4. Replay the pcap and check the alert output.

(Syntax above follows common Snort 2 examples. Snort 3 differs in places, so check your version's docs.)

---
## LEVEL 4 : Advanced
### 4.1 Writing better rules
Narrow to the right protocol, ports and direction; add content matches and options:
```
alert tcp $EXTERNAL_NET any -> $HOME_NET 80 (msg:"Test string in payload"; content:"malicious-test"; nocase; sid:1000002; rev:1;)
```
`$HOME_NET`/`$EXTERNAL_NET` are variables set in the config. Add `flow`, `threshold` and `classtype` options to limit noise and group alerts.

### 4.2 Tuning
- **Threshold/suppress** noisy rules for known benign sources.
- Review top firing SIDs weekly.
- Test rules on clean (benign) traffic before deploying, to measure false positives.

### 4.3 IPS risks
Inline blocking can break business traffic if a rule is wrong. Start in alert-only mode, then move proven rules to block.

### 4.4 Evasion to know about
Fragmentation, encryption (can't inspect content), unusual encodings, slow scans. Preprocessors and normalisation help but aren't perfect.

### 4.5 Suricata
An alternative open-source IDS/IPS with similar rule syntax and multi-threading. Many SOCs use it; skills transfer.

### 4.6 Feeding the SIEM
Send IDS alerts to the SIEM and correlate with endpoint and firewall logs. An IDS alert + a matching endpoint detection is much stronger evidence.

### 4.7 Playbook: IDS alert
```
1. Read rule message, SID, source/destination, ports, time.
2. Internal or external source? Critical asset targeted?
3. Is it a known false positive? (tuning list)
4. Check for a response/success: firewall, endpoint, application logs.
5. Enrich source IP; search for the same source in other logs.
6. True positive: escalate/contain (block IP, isolate host). False positive: close + suggest tuning.
7. Document.
```

---
## Check yourself
1. IDS vs IPS in one sentence each.
2. Why does an IPS need to be inline?
3. What can go wrong when a prevention rule is too broad?
4. Read the rule `alert tcp any any -> any 22 (msg:"SSH"; sid:1;)` and explain each part.
5. Why must you test a rule on benign traffic?

**You've finished the path. Now go to `labs/` and build things.**
