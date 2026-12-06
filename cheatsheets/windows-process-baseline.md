# Windows Process Baseline

| Process | Expected parent | Path | Notes / red flags |
|---|---|---|---|
| `System` (PID 4) | None | n/a | Kernel. Anything else called "System" is fake |
| `smss.exe` | System | `System32` | Session manager. One master instance |
| `csrss.exe` | smss (which exits, so the parent looks missing) | `System32` | Runs as SYSTEM, not as a user |
| `wininit.exe` | smss (exits) | `System32` | Session 0, single instance |
| `services.exe` | wininit.exe | `System32` | Single instance |
| `lsass.exe` | wininit.exe | `System32` | Single instance. Credential target; look for `lsass` access/dumping |
| `svchost.exe` | services.exe | `System32` | Many instances OK, but must have `-k <group>`. Different parent = suspicious |
| `winlogon.exe` | smss (exits) | `System32` | Handles logon |
| `explorer.exe` | userinit.exe (exits) | `C:\Windows` | One per logged-in user |
| `RuntimeBroker.exe` | svchost.exe | `System32` | Several instances normal |
| `taskhostw.exe` | svchost.exe | `System32` | |

## Typical masquerading tricks
- Misspellings: `scvhost.exe`, `svch0st.exe`, `lsasss.exe`, `expl0rer.exe`
- Right name, wrong folder (Temp, AppData, Downloads)
- Wrong parent (e.g. `cmd.exe > svchost.exe`)
- Duplicate of a single-instance process
- Wrong user context

## Suspicious parent > child pairs
- `winword.exe` / `excel.exe` > `powershell.exe` / `cmd.exe` / `wscript.exe`
- `outlook.exe` > any script engine
- `w3wp.exe` > `cmd.exe` (possible web shell)
- `mshta.exe`, `rundll32.exe`, `regsvr32.exe` spawning network activity
