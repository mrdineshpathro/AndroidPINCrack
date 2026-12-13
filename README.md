# AndroidPINCrack 2.0.0

**Offline Android authentication education and synthetic security research.** By Dinesh Pathro.

[![Python](https://img.shields.io/badge/python-3.10%2B-blue)](https://www.python.org/) [![CI](https://github.com/mrdineshpathro/AndroidPINCrack/actions/workflows/ci.yml/badge.svg)](https://github.com/mrdineshpathro/AndroidPINCrack/actions/workflows/ci.yml) [![License](https://img.shields.io/badge/license-not--specified-lightgrey)](#license)

> **Safety scope:** This modernization removes the original credential-guessing utility. The new framework operates only on its own synthetic lab fixtures. It does not accept extracted Android credential databases or target hashes, recover real device credentials, bypass lock screens, or modify devices. No internet or telemetry is needed.

## Screenshots

No screenshots are included yet; the interactive terminal experience is still a compact CLI rather than the planned full-screen research dashboard. Examples below show real command output generated locally.

## Architecture

```text
Typer/Rich CLI ──> analyzer / bounded policy simulator ──> app-generated in-memory fixtures
       ├────────> curated Android/Samsung research notes
       ├────────> diagnostics (informational; no GPU probing)
       └────────> redacted JSON / CSV / Markdown / TXT / HTML / optional PDF reports
```

There are no device interfaces, external hash loaders, or network services in the execution path.

## What changed / audit

The original single-file script was a Python 2-era `optparse` command-line guessing tool. Static review found: byte/string incompatibilities in `hashlib` inputs on Python 3; an inconsistent uppercase bytes-vs-string digest comparison; integer salt handling and hex formatting that do not establish a valid device format; hash slicing assumptions; a wordlist path with no context manager or encoding/size validation; an off-by-one candidate-length loop; uncaught file errors; no bounded work or throttling; and unsupported implications that a single “default” or Samsung routine represented Android devices. It used unused imports/variables and globally executed CLI parsing at import time. Historical algorithms are not retained as a real-device recovery feature. See [migration notes](docs/migration.md).

## Install

```bash
python -m venv .venv
. .venv/bin/activate       # Windows: .venv\Scripts\activate
python -m pip install --upgrade pip
python -m pip install .
# Optional features
python -m pip install '.[dashboard,pdf,diagnostics]'
```

For a source checkout, use `python -m pip install .` (or `python -m pip install -e '.[dev,dashboard]'` for development). An install directly from GitHub is `python -m pip install 'git+https://github.com/mrdineshpathro/AndroidPINCrack.git'` (subject to the repository's unspecified license terms). `pipx install .` is suitable for an isolated CLI. Build a wheel with `python -m build`, then install `python -m pip install dist/androidpincrack-2.0.0-py3-none-any.whl`. Docker is also provided: `docker build -t androidpincrack . && docker run --rm androidpincrack --version`. GUI dependency group is optional and comparatively large: `python -m pip install '.[gui]'` (the desktop entry point is currently a minimal educational shell, not a full analytics GUI).

## Quick start

```console
androidpincrack --help
androidpincrack --version
androidpincrack --no-color --quiet doctor
androidpincrack --verbose doctor
androidpincrack --debug doctor
androidpincrack doctor --json
androidpincrack lab demo --attempts 7 --threshold 5
androidpincrack lab generate --kind pin --length 6
androidpincrack analyze strength --pin       # hidden prompt; value is not saved
androidpincrack research android
androidpincrack research samsung
androidpincrack research gatekeeper
androidpincrack report generate --format markdown --output report.md
androidpincrack dashboard                 # optional Textual
androidpincrack self-test
```

Implemented command tree includes `interactive`, `lab demo|generate|reset`, `analyze strength|entropy`, `research android|samsung|gatekeeper`, `report generate`, `dashboard`, `doctor`, and `self-test`. Report formats: JSON, CSV, Markdown, HTML, TXT, and optional PDF. The analyzer accepts values through a hidden prompt (not command arguments) and does not persist them; avoid shell history and terminal recording. A generated lab sample is intentionally printed for the classroom exercise and should not be reused as a real credential.

## Capabilities and boundaries

| Area | Status |
|---|---|
| Local strength/entropy estimates, policy simulation, salted synthetic PBKDF2 fixture | Implemented, bounded |
| Android, Gatekeeper, Weaver, Keystore/FBE/FDE research notes | Conceptual notes; version/device dependent, not a compatibility matrix |
| Diagnostic OS/runtime reporting | Implemented; optional memory data via psutil; GPU is deliberately not probed |
| TUI | Optional minimal Textual landing screen |
| Desktop GUI | Optional minimal PySide6 shell; full dashboard/graphs not implemented |
| Reports | JSON/CSV/Markdown/TXT/HTML; optional basic PDF adapter |
| Brute force, wordlists, real hash formats, device interfaces, GPU cracking | Explicitly not supported |

Entropy values are idealized mathematical estimates, not measured compromise times. A user-entered analyzer value exists transiently in process memory; Python cannot guarantee secure zeroization. Reports contain metadata/results only, and never accept plaintext credential fields as an input workflow. Do not include sensitive data in arbitrary report result dictionaries when using the Python API.

## Research methodology

See [Android authentication overview](docs/android-authentication.md), [threat model](docs/threat-model.md), and [laboratory guide](docs/laboratory.md). Device behavior varies by release, OEM, hardware, provisioning, and policy; consult primary Android documentation for deployment-specific facts. This project makes no claim to assess a phone.

## Platforms

The package targets Python 3.10+. It is designed to use standard Python paths and should be usable wherever supported Python and dependencies are available (Linux, Windows, macOS, WSL, ARM64, and potentially Termux). This repository's current automated CI validates Ubuntu, Windows, and macOS on selected Python versions; it does **not** certify Kali, Debian derivatives, Arch, Fedora, Termux, every architecture, or Python 3.14. Optional GUI support depends on Qt wheels and platform availability.

## Development

```bash
python -m pip install -e '.[dev]'
pytest --cov=androidpincrack --cov-report=term-missing
ruff check .
mypy src/androidpincrack
bandit -r src/androidpincrack
pip-audit
```

See [contributing](CONTRIBUTING.md), [security policy](SECURITY.md), and [roadmap](ROADMAP.md). The test suite uses synthetic fixture values only. Coverage is a measured result, not a target claim; no coverage badge is published.

## License

The supplied upstream repository contained no license file or explicit license declaration. This update preserves attribution and does not add or infer a license. Until the copyright holder specifies terms, reuse and redistribution permissions are unclear. See `LICENSE` status in [CHANGELOG](CHANGELOG.md).

## Author and ethical use

Dinesh Pathro. Use for authorized education and defensive security learning only. This is not a device recovery tool, forensic acquisition tool, or production authentication library.
