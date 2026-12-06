# 06 : Network Traffic Analysis

---
## LEVEL 0 : Words you need
| Term | Simple definition |
|---|---|
| **IP address** | A device's address on a network. |
| **Port** | A numbered "door" on a device (80 web, 443 HTTPS, 22 SSH, 3389 RDP, 445 SMB). |
| **Protocol** | The agreed language (TCP, UDP, HTTP, DNS...). |
| **Packet** | A small chunk of data sent over a network. |
| **TCP / UDP** | TCP: reliable, connection-based. UDP: fast, no connection. |
| **DNS** | Turns names (example.com) into IP addresses. |
| **Firewall** | Allows or blocks traffic by rules. |
| **VPN** | An encrypted tunnel into the company network. |
| **DMZ** | A buffer zone for public-facing servers. |
| **NAT** | Many internal devices sharing one public IP. |
| **Proxy** | A middleman for web traffic. |
| **PCAP** | A file of captured packets. |
| **Flow** | A summary of a conversation (who, to whom, how much). |
| **Beaconing** | Regular "check-in" calls from malware to its C2 server. |
| **Exfiltration** | Stealing data out of the network. |
| **Perimeter** | The edge between inside and the internet. |

---
## LEVEL 1 : The idea
Computers must talk over the network to do anything, and so do attackers. Network data shows *who talked to whom, when, and sometimes what they said*, which helps you confirm or reject what the endpoint logs suggest.

---
## LEVEL 2 : How it works
### TCP/IP layers
| Layer | Examples | You can learn |
|---|---|---|
| Application | HTTP, DNS, SMTP, SSH | URLs, queries, user-agents |
| Transport | TCP, UDP | Ports, SYN/ACK/RST flags |
| Internet | IP | Source and destination |
| Link | Ethernet, MAC | Local network details |

### Directions
- **North-South:** between inside and outside (watch for C2, exfiltration)
- **East-West:** inside to inside (watch for lateral movement)

### Ways to observe
Logs (firewall, VPN, DNS, proxy), flow data, full packet capture (tap or mirror port, Wireshark/tcpdump).
*Logs show that something happened; packets show what was in it.*

### Perimeter
Firewall, VPN gateway, DMZ servers, IDS/IPS, proxy. Keep an **asset list** (IP, host, owner, criticality) to judge impact.

---
## LEVEL 3 : Do it (L1 skills)
### Reading a firewall log
Look at: time, action (allow/block), protocol, source IP:port, destination IP:port. Ask: one source hitting many ports/hosts? Blocked then allowed? Internal host calling out to a strange place?

### Reading a VPN log
Many failures across common usernames (admin, guest, user) and then a success = brute force that worked. Check the user's normal country/ISP.

### Detecting scans
| Type | Meaning |
|---|---|
| External | From the internet at you, common noise |
| Internal | From inside, more serious |
| Horizontal | One port across many hosts |
| Vertical | Many ports on one host |

| Technique | Looks like |
|---|---|
| Ping sweep | ICMP echo to many sequential IPs |
| TCP SYN scan | Many SYNs, few completed handshakes, many RSTs |
| TCP connect scan | Many complete short connections |
| UDP scan | Many ICMP "port unreachable" replies |

Triage: internal or external? blocked? followed by success? authorised vulnerability scanner? Same source elsewhere?

### Putting a story together
Port scan > VPN brute force > login success > internal access > odd outbound traffic > large transfer. Write it as **one timeline**.

### Basic Wireshark display filters
```
ip.addr == 203.0.113.9
tcp.port == 443
dns
dns.qry.name contains "example"
http.request
tcp.flags.syn == 1 && tcp.flags.ack == 0
```

### Basic tcpdump
```bash
tcpdump -i eth0 -nn port 53          # DNS traffic
tcpdump -nn -r capture.pcap host 203.0.113.9
```

---
## LEVEL 4 : Advanced
### 4.1 DNS tunnelling and beaconing
- **Signs:** many unique long/random subdomains to one domain, lots of TXT/NULL queries, steady timing.
- **Why:** data hidden inside DNS names (out) and DNS answers (in); DNS is often allowed through firewalls.
- **Check:** entropy of subdomains, volume per host, domain age/reputation, query-type mix. Decode suspicious TXT data (base64).

### 4.2 Beacon detection by timing
Malware often calls home at regular intervals (with jitter). A low spread of intervals between connections to the same destination is a hint. `scripts/beacon_check.py` computes this from timestamps.

### 4.3 Other things to hunt
- Large outbound transfers to rare destinations (exfiltration)
- SMB/RDP/WinRM between workstations (lateral movement)
- Rare user-agents or connections to newly registered domains
- Long-lived connections with tiny regular data (C2)
- Protocol on the wrong port (e.g. SSH on 443)

### 4.5 Tools to grow into
- **Zeek:** turns traffic into rich logs (conn, dns, http, ssl)
- **Wireshark / tshark:** deep packet inspection
- **TLS fingerprinting (JA3/JA4):** identify client software even when traffic is encrypted
- **NDR** (network detection & response) products

### 4.6 Encrypted traffic
You can't read the content, but you can see destination, timing, size, certificate details and fingerprints.

### 4.7 Playbook: suspected port scan / brute force
```
1. Identify source IP, targets, ports, timeframe.
2. Internal or external? Authorised scanner? (ask vuln-management team)
3. Check whether any connection succeeded (firewall allows, auth successes).
4. Enrich source IP (AbuseIPDB, geo, past alerts).
5. If external noise only: close, consider blocking/rate-limiting.
6. If internal source or any success: escalate, isolate the host, check lateral movement.
7. Document timeline and IOCs.
```

---
## Check yourself
1. North-South vs East-West: which is harder to see and why?
2. How does a SYN scan differ from a connect scan in logs?
3. What makes DNS tunnelling look different from normal DNS?
4. Why can't you rely on the firewall log alone to confirm data theft?
5. Write a Wireshark filter to show only DNS queries containing "update".

**Next:** `07-ids-ips-snort.md`
