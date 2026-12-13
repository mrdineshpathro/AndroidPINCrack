"""Android authentication overview: conceptual, version/device dependent."""

NOTES = {
    "scope": "Android's authentication stack is layered; exact behavior depends on OS release, vendor, hardware, enrollment and policy.",
    "legacy": "Older releases and vendor builds used software-mediated credential verification and disk-encryption flows that varied over time. Historical descriptions must not be generalized to current devices.",
    "gatekeeper": "Gatekeeper is a trusted authentication component that verifies credential handles and applies throttling, commonly inside a TEE or secure environment. Implementations are platform/vendor dependent.",
    "weaver": "Weaver is a secure storage interface intended to bind keys to user-provided secrets while enforcing hardware-backed throttling when supported. Availability and integration vary.",
    "keystore": "Android Keystore provides application-scoped cryptographic key management; keys may be hardware-backed. It is not a password database or a universal lock-screen credential verifier.",
    "hardware": "TEE/StrongBox can isolate key operations and enforce security properties, subject to device support, provisioning and API use. StrongBox is separate secure hardware where present.",
    "encryption": "File-based encryption (FBE) supports per-user/device-encrypted storage; full-disk encryption (FDE) is a legacy architecture on older devices. Exact unlock dependencies vary.",
    "modern": "Modern releases add layered controls such as hardware-backed key management, verified boot, scoped APIs and throttling. This library does not assess any individual phone.",
    "limitations": "This educational summary is not a compatibility matrix, forensic procedure, or guarantee about any specific device. Consult primary Android documentation for version-specific facts.",
}


def get_notes() -> dict[str, str]:
    """Return documented high-level Android concepts."""
    return dict(NOTES)
