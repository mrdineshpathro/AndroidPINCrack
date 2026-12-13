<div align="center">

# 🔐 AndroidPINCrack

### Android authentication research & synthetic security labs

**Offline-first • Privacy-conscious • Synthetic fixtures only**

[![Python](https://img.shields.io/badge/Python-3.10%E2%80%933.14-blue?logo=python&logoColor=white)](https://www.python.org/)
[![CI](https://github.com/mrdineshpathro/AndroidPINCrack/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/mrdineshpathro/AndroidPINCrack/actions/workflows/ci.yml)
[![Release](https://img.shields.io/github/v/release/mrdineshpathro/AndroidPINCrack?display_name=tag)](https://github.com/mrdineshpathro/AndroidPINCrack/releases)
[![License](https://img.shields.io/badge/license-not%20specified-lightgrey)](#-license-status)

**By Dinesh Pathro** · [Documentation](docs/index.md) · [Security policy](SECURITY.md) · [Roadmap](ROADMAP.md)

</div>

> [!IMPORTANT]
> AndroidPINCrack is an **educational research framework—not a device-unlocking tool**. It only simulates authentication with application-generated synthetic fixtures. It does not accept extracted Android hashes or credential databases, guess real credentials, bypass lock screens, or modify devices.

## ✨ What it does

- 🧪 **Synthetic lab:** generate salted demo fixtures and run bounded lockout/rate-limit exercises.
- 🔎 **Local strength checks:** assess PIN/password length, simple patterns, character classes, and estimated entropy. Input is prompted locally and is not saved or transmitted.
- 📚 **Android research notes:** learn about Gatekeeper, Weaver, Keystore, TEE/StrongBox, FBE/FDE, and vendor variation—with explicit limits on device-specific claims.
- 🩺 **Diagnostics:** inspect Python, OS, terminal, optional dependencies, and permissions. GPU attack capability is deliberately out of scope.
- 🧾 **Reports:** export educational results as JSON, CSV, Markdown, TXT, or HTML; PDF is optional. Sensitive-looking field names are redacted.
- 🖥️ **Optional interfaces:** a compact Textual dashboard and a minimal PySide6 educational shell are available as optional extras.

### 🔐 Safety boundary

| Included | Explicitly excluded |
|---|---|
| Generated synthetic examples and bounded simulations | Real-device credential recovery or unrestricted guessing |
| Conceptual, version-dependent Android architecture notes | Extracted hash/database/wordlist input |
| Local mathematical estimates (not compromise-time claims) | Lock-screen bypass, device modification, or GPU cracking |

The synthetic PBKDF2 fixture format is solely for teaching and is **not** an Android authentication format or a production credential-storage recommendation.

## 🚀 Install

Python **3.10–3.14** is the declared target. The CI matrix exercises supported versions on Ubuntu, Windows, and macOS; other distributions and environments may need platform-specific dependency support.

```bash
python -m venv .venv
# Linux/macOS
. .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install .
```

Optional extras:

```bash
python -m pip install '.[dashboard]'   # Textual terminal interface
python -m pip install '.[gui]'         # PySide6 shell
python -m pip install '.[pdf]'         # ReportLab PDF export
python -m pip install '.[diagnostics]' # psutil memory details
```

For development: `python -m pip install -e '.[dev,dashboard]'`. Source installation is also available with `python -m pip install 'git+https://github.com/mrdineshpathro/AndroidPINCrack.git'`; review the license status below before redistribution. Build wheel and source distributions locally with `python -m build`.

## ⚡ Quick start

```console
androidpincrack --help
androidpincrack --version
androidpincrack doctor --json
androidpincrack lab demo --attempts 7 --threshold 5
androidpincrack lab generate --kind pin --length 6
androidpincrack analyze strength --pin       # hidden local prompt
androidpincrack analyze entropy
androidpincrack research android
androidpincrack research gatekeeper
androidpincrack research samsung
androidpincrack report generate --format markdown --output lab-report.md
androidpincrack dashboard                     # optional Textual extra
androidpincrack self-test
```

`lab generate` deliberately prints its generated sample for classroom comparison; do not reuse it as a real credential. Analyzer input is hidden at the terminal and is not persisted, but Python cannot guarantee secure zeroization of process memory. Avoid terminal recording and shell history for sensitive real-world credentials; this tool is intended for synthetic examples.

## 🧭 Command reference

| Command | Purpose |
|---|---|
| `doctor [--json]` | Informational environment diagnostics |
| `interactive` | Small guided menu |
| `lab demo` | Bounded failed-attempt/lockout simulation |
| `lab generate` / `lab reset` | Generate an in-memory synthetic fixture / clear volatile lab state |
| `analyze strength` / `analyze entropy` | Local, hidden-prompt strength and entropy estimates |
| `research android\|samsung\|gatekeeper` | High-level architecture notes |
| `report generate` | JSON, CSV, Markdown, TXT, HTML; optional PDF |
| `dashboard` | Optional Textual starter dashboard |
| `self-test` | Fast offline synthetic sanity checks |

Global flags include `--version`, `--no-color`, `--quiet`, `--verbose`, and `--debug`. Entropy is an idealized heuristic—not a measured attack time or a statement about a particular phone.

## 🏗️ Architecture

```text
Typer / Rich CLI
   ├── local strength + entropy analysis
   ├── bounded policy simulation ──> generated in-memory synthetic fixtures
   ├── curated Android research notes
   ├── non-invasive host diagnostics
   └── redacted educational report renderers

No device interface • no external hash loader • no network service • no telemetry
```

## 📖 Research & documentation

Start with the [Android authentication overview](docs/android-authentication.md), [synthetic laboratory guide](docs/laboratory.md), [threat model](docs/threat-model.md), and [migration notes](docs/migration.md). The docs link to primary Android sources and distinguish documented platform concepts from device/OEM assumptions. They are not a forensic guide or compatibility guarantee.

## 🧪 Verification

The maintained CI matrix runs tests across **Ubuntu, Windows, and macOS on Python 3.10–3.14**. The quality job enforces at least 95% measured line coverage and runs Ruff, Mypy, and package builds. Security workflows include Bandit, pip-audit, and CodeQL. Local development commands:

```bash
python -m pip install -e '.[dev,dashboard]'
pytest --cov=androidpincrack --cov-report=term-missing
ruff check .
mypy src/androidpincrack
bandit -r src/androidpincrack
pip-audit --skip-editable
```

## 🖼️ Screenshots

No product screenshots are published yet. The dashboard is intentionally described as a starter interface rather than a finished analytics application; contributions to usability and accessibility are welcome.

## 🤝 Contributing

Documentation, accessibility, packaging, and synthetic-only lab improvements are welcome. Please read [CONTRIBUTING.md](CONTRIBUTING.md) and never include real credentials, device dumps, or personal information in an issue or test fixture.

## 🛣️ Roadmap

See [ROADMAP.md](ROADMAP.md) for planned work, including stronger research references, report-schema validation, and expanded dashboard usability. Full desktop analytics and broad device-compatibility claims are not current features.

## 👤 Author

**Dinesh Pathro** · [GitHub repository](https://github.com/mrdineshpathro/AndroidPINCrack)

## ⚖️ License status

The upstream repository did not specify a license. No license has been inferred or granted by this project update; copyright remains with its holders and reuse/redistribution permissions are unclear. See [LICENSE](LICENSE). A maintainer decision is needed before promoting redistribution.

## 🛡️ Ethical use

For authorized education and defensive learning only. This project is not an Android recovery, device-forensics acquisition, authentication bypass, or production credential-storage product.
