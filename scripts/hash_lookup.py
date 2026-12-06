#!/usr/bin/env python3
"""
Look up file hashes on VirusTotal (API v3).

Usage:
    export VT_API_KEY="your_free_api_key"
    python3 hash_lookup.py <sha256> [<sha256> ...]

Notes:
- Free keys are rate-limited (a few requests per minute).
- Only send hashes, never upload sensitive company files to public services.
"""
import os
import sys
import time
import requests

API = "https://www.virustotal.com/api/v3/files/{}"


def lookup(h: str, key: str) -> str:
    r = requests.get(API.format(h), headers={"x-apikey": key}, timeout=20)
    if r.status_code == 404:
        return f"{h}: not found on VirusTotal"
    if r.status_code != 200:
        return f"{h}: error {r.status_code}"
    attrs = r.json()["data"]["attributes"]
    stats = attrs["last_analysis_stats"]
    name = attrs.get("meaningful_name", "n/a")
    return (f"{h}: malicious={stats['malicious']} suspicious={stats['suspicious']} "
            f"harmless={stats['harmless']} name={name}")


def main() -> None:
    key = os.environ.get("VT_API_KEY")
    if not key:
        sys.exit("Set VT_API_KEY first.")
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    for h in sys.argv[1:]:
        print(lookup(h.strip().lower(), key))
        time.sleep(16)  # stay under the free-tier rate limit


if __name__ == "__main__":
    main()
