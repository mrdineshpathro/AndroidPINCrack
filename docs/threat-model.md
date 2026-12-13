# Threat model and privacy

**In scope:** accidental credential disclosure through CLI workflows/reports; unsafe fixture parsing; unbounded simulations; claims that conflate an educational model with a real device. Mitigations include hidden local prompts, no network/telemetry, non-persistent lab state, capped input lengths/iterations/attempts, generated-only fixture creation, escaped HTML, and explicit scope notices.

**Out of scope:** protecting a compromised host, secure memory zeroization (not guaranteed by Python), malicious dependencies, user shell/session recording, device assessment, real credential verification, and arbitrary Python API caller data. Keep the machine trusted and do not put sensitive values into shell history, report metadata, logs, or tests. No external hash/database loader exists.
