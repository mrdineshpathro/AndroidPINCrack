# Contributing

Contributions to documentation, accessibility, tests, careful Android architecture references, packaging, and synthetic-only exercises are welcome. Do not submit credential recovery, device extraction, bypass, brute-force, wordlist, GPU cracking, or telemetry functionality.

1. Create a virtual environment and install `python -m pip install -e '.[dev]'`.
2. Make a focused change with tests; test data must be synthetic.
3. Run `pytest`, `ruff check .`, `mypy src/androidpincrack`, and `bandit -r src/androidpincrack` where available.
4. Explain platform coverage and limitations without overstating support.

Use clear imperative commit subjects (Conventional Commit style encouraged). Pull requests should describe behavior, safety impact, tests, and documentation changes. No project-specific CLA is currently required.
