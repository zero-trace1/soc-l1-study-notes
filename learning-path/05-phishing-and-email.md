# 05 : Phishing & Email Analysis

---
## LEVEL 0 : Words you need
| Term | Simple definition |
|---|---|
| **Phishing** | A fake message that tricks you into giving info or running something. |
| **Spear phishing** | Phishing aimed at one specific person/org. |
| **Whaling** | Spear phishing aimed at executives. |
| **Smishing / Vishing** | Phishing by SMS / phone call. |
| **BEC** | Business Email Compromise: fake or hijacked email to trick staff into paying money or sending data. |
| **Spoofing** | Faking the sender address. |
| **SMTP / POP3 / IMAP** | Protocols to send (SMTP) and receive (POP3/IMAP) email. |
| **MX record** | DNS record that says which server receives a domain's mail. |
| **Header** | Metadata at the top of an email (From, To, route, authentication). |
| **SPF / DKIM / DMARC** | Email authentication checks that show if a sender is allowed/genuine. |
| **Payload** | The harmful part (malware, malicious link). |
| **Macro** | Code embedded in Office documents. |
| **Base64** | A way to turn files into text; attachments in emails use it. |
| **Defang** | Make a link/IP unclickable (`hxxp[://]evil[.]com`). |
| **Sandbox** | A safe isolated environment to run suspicious files. |

---
## LEVEL 1 : The idea
Phishing works on people, not computers: urgency, fear, authority, curiosity. Your job is to check the email's *technical truth* (where it really came from, where links really go) instead of how it looks.

---
## LEVEL 2 : How it works
### How an email travels
Sender client > SMTP to their server > DNS (MX lookup) > recipient server > POP3/IMAP to recipient.

### Parts of an email
- **Header:** From, To, Reply-To, Subject, Date, `Received:` chain, `Authentication-Results`.
- **Body:** text or HTML (hides link targets behind text).
- **Attachments:** base64-encoded inside the message.

### Authentication in one table
| Check | Asks | Fail means |
|---|---|---|
| SPF | Is this server allowed to send for this domain? | Sender IP not authorised |
| DKIM | Is the message signed and unchanged? | Tampered or unsigned |
| DMARC | Do SPF/DKIM match the visible From domain and what's the policy? | Domain not protected/aligned |
*Passing doesn't mean safe: attackers can use their own look-alike domains with valid SPF/DKIM.*

### Red flags
Look-alike domain, urgency, generic greeting, mismatched Reply-To, shortened links, double extensions (`invoice.pdf.exe`), unexpected attachments, requests for credentials or payment changes.

---
## LEVEL 3 : Do it (L1 skills)
1. **View the raw message** (Ctrl+U in Thunderbird, "Show original" in Gmail).
2. Compare **From**, **Reply-To**, **Return-Path**.
3. Read the **bottom-most `Received:`** for the originating IP.
4. Check **SPF/DKIM/DMARC** results.
5. **Extract and defang** all URLs, IPs, domains.
6. **Hash attachments** and check them (VirusTotal), or detonate in a sandbox.
7. **Check URLs** in URLScan.io/VirusTotal. Never click them on your own machine.
8. **Scope:** who else got this email? Search the mail gateway for sender/subject/hash.
9. **Act:** block sender/URLs, purge mail, notify users, reset passwords if anyone entered credentials.
10. **Document** with the template.

Script to speed up steps 1-6: `scripts/eml_parser.py`.

---
## LEVEL 4 : Advanced
### 4.1 Modern phishing styles
- **BEC:** no malware, just a convincing request (invoice change, gift cards).
- **AiTM phishing kits:** proxy a real login page and steal session cookies, bypassing MFA. Signs: login from unusual IP right after a user click; new MFA device registered.
- **QR-code phishing (quishing):** link hidden in an image so email scanners miss it.
- **HTML smuggling / ISO / OneNote attachments:** containers that bypass simple file filters.
- **Thread hijacking:** attacker replies inside a real conversation from a compromised mailbox.
- **MFA fatigue:** spamming push approvals until the user accepts.

### 4.2 Deeper header analysis
Alignment (does the SPF domain match the visible From?), unusual `X-` headers, message-ID domain mismatches, forged `Received:` lines (only trust the ones added by your own servers).

### 4.3 Detection ideas (mail gateway / SIEM)
- New domain (registered days ago) + login-related words in subject
- Reply-To domain differs from From domain
- Email followed by a sign-in from a new country within the hour
- Mailbox rule created to auto-delete or forward (BEC sign)

### 4.4 Playbook: reported phishing email
```
1. Receive report > create ticket.
2. Extract headers, URLs, attachments (defang).
3. Auth check: SPF/DKIM/DMARC; compare From/Reply-To.
4. Enrich: URL/domain/hash reputation; sandbox attachment.
5. Scope: search all mailboxes for the same sender/subject/URL/hash.
6. Did anyone click or open? Check proxy logs, EDR, sign-in logs.
7. If yes: reset password, revoke sessions, check mailbox rules, isolate host if malware.
8. Contain: block sender/domain/URL, purge emails.
9. Tell the reporter and affected users.
10. Document IOCs and lessons (e.g. awareness reminder).
```

### 4.5 Automation
Auto-extract indicators, auto-lookup, auto-search mailboxes. Keep a human decision before purging or blocking at scale.

---
## Check yourself
1. Why can a phishing email pass SPF/DKIM/DMARC?
2. What is the difference between phishing and BEC?
3. What do you do first if a user says "I entered my password"?
4. Why do you read the *bottom-most* Received header?
5. Write the defanged version of `https://login.example-secure.com/a.php`.

**Next:** `06-network-analysis.md`
