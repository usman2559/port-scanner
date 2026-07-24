# 🔍 TCP Port Scanner

A multi-threaded Python CLI port scanner with banner grabbing, built for
**authorized** reconnaissance on lab environments and systems you own or
have explicit permission to test.

## ⚠️ Legal & Ethical Use
This tool is for authorized security testing only — lab environments,
localhost, CTF ranges, or systems you have explicit written permission to
scan. Unauthorized port scanning of systems you don't own may be illegal
in your jurisdiction. The author is not responsible for misuse.

## Features
- Multi-threaded scanning (configurable thread count) for speed
- Banner grabbing on open ports to identify running services
- Flexible port input: ranges (`1-1024`) or lists (`22,80,443`)
- Clean, readable console output with scan timing

## Usage
```bash
python3 scanner.py --target 127.0.0.1 --ports 1-1024
python3 scanner.py --target 192.168.1.1 --ports 22,80,443 --threads 100
```

## Tested Output (localhost, verifying detection logic)
```
=======================================================
  TCP PORT SCANNER
=======================================================
  Target : 127.0.0.1
  Ports  : 11 port(s) to scan
  Threads: 50
=======================================================

  ⚠️  For authorized testing only.

  [OPEN]   Port 8888   | No banner

=======================================================
  Scan complete in 1.0s — 1 open port(s) found
=======================================================
```
*(Verified against a local test HTTP server to confirm open-port detection works correctly.)*

## Requirements
- Python 3.6+
- No external dependencies

## License
MIT
