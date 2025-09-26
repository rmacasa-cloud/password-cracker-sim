# Password Cracker Simulation (Educational)

**Purpose:** Show why short/weak passwords are unsafe by simulating a small brute-force and checking a wordlist.

⚠️ For learning only. Do not use against systems you do not own or have permission to test.

## Features
- Brute force over a tiny charset for short targets
- Wordlist check (top common passwords)
- Hash demo using SHA-256

## Quick Start
```bash
python3 main.py --mode brute --target "abc"
python3 main.py --mode wordlist --target "password"
python3 main.py --mode hash --target "hello123"
```

## Notes
- Runs on Python 3 standard library only
- Limits are intentional to keep runs fast and classroom-safe

## License
MIT
