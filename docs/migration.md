# Migration from the legacy script

Version 2 removes the root `AndroidPINCrack.py` command-line guessing implementation and its `-H/--hash`, `--salt`, `--wordlist`, charset and model options. These options enabled credential guessing and used assumptions that are not valid across Android versions/devices. There is intentionally no compatibility mode or migration of real hashes.

Install the package and use `androidpincrack lab demo`, `lab generate`, `analyze strength`, and `research android` for safe synthetic learning. Python imports are now namespaced under `androidpincrack`; there is no equivalent of legacy `hashDefault`, `hashSamsung`, or `generateHash`. The synthetic PBKDF2 format is purpose-built for demos, not a replacement Android format.
