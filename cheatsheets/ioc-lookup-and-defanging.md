# IOC Lookup & Defanging Cheat Sheet

## Where to check
| Indicator | Tools |
|---|---|
| IP | AbuseIPDB, VirusTotal, Shodan, GreyNoise |
| Domain / URL | VirusTotal, URLScan.io, urlhaus |
| File hash | VirusTotal, MalwareBazaar, Hybrid Analysis |
| Email | Header analysers, MXToolbox, sandbox |

## Defanging
```
http://evil.example.com/a.php  ->  hxxp[://]evil[.]example[.]com/a[.]php
203.0.113.10                   ->  203[.]0[.]113[.]10
user@example.com               ->  user[@]example[.]com
```

## Hashing a file
```bash
sha256sum file.bin          # Linux
Get-FileHash file.bin       # PowerShell (SHA256 by default)
```

## Decoding base64
```bash
echo 'SGVsbG8=' | base64 -d
```
PowerShell encoded commands (`-enc`) are UTF-16LE base64. CyberChef: *From Base64* then *Decode text (UTF-16LE)*.
