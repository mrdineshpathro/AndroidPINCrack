# Synthetic laboratory

The lab generates its own random salt and PBKDF2-HMAC-SHA256 fixture, and provides constant-time comparison for an explicitly supplied candidate through the Python API. The CLI does not load arbitrary hashes, credential files, wordlists, device backups, or databases. Policy exercises count declared failures only; they do not enumerate guesses.

`lab generate` prints the deliberately generated sample so a classroom can compare behavior. It is not stored by the application. `lab reset` reports that volatile state is cleared; this release has no persistent lab state. The PBKDF2 iteration parameter is educational and is not an Android authentication format or recommended deployment setting.
