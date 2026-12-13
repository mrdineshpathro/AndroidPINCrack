"""Transparent entropy estimates; not attack-time predictions."""

import math
from dataclasses import dataclass


@dataclass(frozen=True)
class EntropyEstimate:
    bits: float
    alphabet_size: int
    length: int
    method: str = "length × log2(estimated alphabet); idealized upper bound"


def estimate_entropy(secret: str, *, alphabet_size: int | None = None) -> EntropyEstimate:
    """Estimate idealized entropy from observed character classes.

    This is an upper-bound heuristic, not a claim about randomness or crack time.
    """
    if not isinstance(secret, str) or not secret:
        raise ValueError("secret must be a non-empty string")
    if alphabet_size is None:
        sizes = (26, 26, 10, 33)
        alphabet_size = sum(
            s
            for present, s in zip(
                (
                    any(c.islower() for c in secret),
                    any(c.isupper() for c in secret),
                    any(c.isdigit() for c in secret),
                    any(not c.isalnum() for c in secret),
                ),
                sizes,
                strict=True,
            )
            if present
        )
    if not 1 <= alphabet_size <= 256:
        raise ValueError("alphabet_size must be between 1 and 256")
    return EntropyEstimate(
        round(len(secret) * math.log2(alphabet_size), 2), alphabet_size, len(secret)
    )
