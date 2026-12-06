# Sample Alert Report (FICTIONAL)

> Invented scenario for practice. Names, hosts and IPs are made up (documentation IP ranges and example domains).

**Alert name:** Multiple failed VPN logons followed by success
**Severity:** High
**Verdict:** True positive (escalated)
**Date (UTC):** 2026-01-15

## Summary
An external IP made repeated failed VPN logons against several usernames, then logged in successfully as `r.sharma`. The same account then connected to the finance file server, which is unusual for this user.

## Details
- **Who:** user `r.sharma` (Sales)
- **What:** password-guessing against VPN, a successful login, then SMB access to a finance share
- **When (UTC):** 09:12 - 09:41
- **Where:** VPN gateway `vpn-gw-01`, source `203[.]0[.]113[.]45`, target `fin-srv-01`
- **Why:** 27 failures across 4 usernames in 3 minutes, then a success from the same IP. The user normally connects from an Indian ISP, and this IP is outside that range. Sales staff have no business reason to access the finance server.

## Timeline
| Time (UTC) | Event | Source |
|---|---|---|
| 09:12 | First failed VPN auth from 203[.]0[.]113[.]45 | VPN log |
| 09:15 | 27th failure (users: admin, guest, user, r.sharma) | VPN log |
| 09:16 | Successful VPN login as r.sharma | VPN log |
| 09:31 | SMB connection to fin-srv-01 | Firewall log |
| 09:41 | Large file read on finance share | File server audit |

## Evidence / IOCs
- Source IP: 203[.]0[.]113[.]45 (AbuseIPDB: check reports, attach screenshot)
- Account: r.sharma

## Actions taken
- Checked threat intel for the source IP.
- Confirmed with the user by phone that the login was not theirs.

## Escalation / recommendation
- Escalated to L2 as a likely credential compromise.
- Suggested: disable the account and reset credentials, block the source IP, review finance share access, check for other logins from the same IP.
