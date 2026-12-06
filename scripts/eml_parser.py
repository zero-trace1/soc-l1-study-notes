#!/usr/bin/env python3
"""
Quick triage of a .eml file: key headers, authentication results,
Received chain, defanged URLs, attachments with SHA-256.

Usage: python3 eml_parser.py suspicious.eml
Analyse emails only on a safe machine/VM. Nothing is opened or executed.
"""
import email
import hashlib
import re
import sys
from email import policy

URL_RE = re.compile(r"https?://[^\s\"'<>)]+", re.I)


def defang(s: str) -> str:
    return s.replace("http", "hxxp", 1).replace(".", "[.]").replace("://", "[://]")


def main(path: str) -> None:
    with open(path, "rb") as f:
        msg = email.message_from_binary_file(f, policy=policy.default)

    print("== Key headers ==")
    for h in ("From", "Reply-To", "Return-Path", "To", "Subject", "Date", "Message-ID"):
        print(f"{h}: {msg.get(h)}")

    print("\n== Authentication ==")
    print(msg.get("Authentication-Results") or "none found")
    print("Received-SPF:", msg.get("Received-SPF"))

    print("\n== Received chain (top = last hop, bottom = origin) ==")
    for r in msg.get_all("Received", []):
        print("-", " ".join(r.split()))

    urls, attachments = set(), []
    for part in msg.walk():
        ctype = part.get_content_type()
        if ctype in ("text/plain", "text/html"):
            try:
                urls.update(URL_RE.findall(part.get_content()))
            except Exception:
                pass
        fname = part.get_filename()
        if fname:
            payload = part.get_payload(decode=True) or b""
            attachments.append((fname, ctype, hashlib.sha256(payload).hexdigest()))

    print("\n== URLs (defanged) ==")
    for u in sorted(urls):
        print(defang(u))

    print("\n== Attachments ==")
    for name, ctype, digest in attachments:
        print(f"{name} | {ctype} | sha256={digest}")
    if not attachments:
        print("none")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
