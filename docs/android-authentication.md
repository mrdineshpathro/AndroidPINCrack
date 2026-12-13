# Android authentication architecture (educational overview)

This document distinguishes broad public platform concepts from assumptions. Android and OEM internals evolve; a label does not guarantee availability or behavior on any particular product.

- **Legacy approaches:** Older Android versions and vendor variants used materially different credential verification and encryption flows. The old repository's generic hashing labels were not an accurate universal model.
- **Gatekeeper:** A trusted component used to verify enrolled credentials and mediate throttling in supported configurations. Exact integration and secure hardware placement are device-dependent.
- **Weaver:** A secure key/value-style service intended to protect secret-dependent key release while limiting attempts in supported configurations. Presence and integration are not universal.
- **Android Keystore:** APIs for app cryptographic keys and operations; hardware-backed protection may be available. It is not an interface to retrieve lock credentials.
- **TEE and StrongBox:** Isolated execution/key protection options with distinct implementation and availability constraints. Hardware backing does not imply identical security properties across devices.
- **FBE versus FDE:** File-based encryption supports different storage classes/users and has replaced full-disk encryption on newer devices. Unlock dependencies and migration behavior are release/vendor specific.
- **Secure storage and rate limits:** Platforms combine credential verification, throttling, key management, verified boot, policy and encryption. This project models only a simplified classroom policy counter.

No device probing, extraction, bypass, or compatibility detection is provided. Primary reference starting points are the Android Open Source Project documentation for [Gatekeeper](https://source.android.com/docs/security/features/authentication/gatekeeper), [Weaver](https://source.android.com/docs/security/features/authentication/weaver), [file-based encryption](https://source.android.com/docs/security/features/encryption/file-based), and [Keystore](https://source.android.com/docs/security/features/keystore). These pages describe platform components, not a guarantee about any particular OEM device. This overview is not a device-specific compatibility claim.
