"""Short guided learning exercises."""

SCENARIOS = {
    "salt": "Create two synthetic fixtures with the same sample secret. Their random salts should differ, and so should their digests.",
    "policy": "Simulate failures against a configurable threshold. Observe lockout without generating or testing candidate credentials.",
    "storage": "Compare a plaintext string with a salted, iterated synthetic digest. Neither is suitable for storing real device credentials.",
    "entropy": "Compare a short numeric example with a long mixed-character example. Entropy is an idealized estimate, not measured attack time.",
}
