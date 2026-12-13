"""Synthetic-only lab fixture and bounded policy demonstration."""

import hashlib
import hmac
import secrets
from dataclasses import dataclass

from androidpincrack.constants import DEFAULT_PBKDF2_ITERATIONS
from androidpincrack.core.policies import AuthPolicy, PolicySession


@dataclass(frozen=True)
class SyntheticFixture:
    salt_hex: str
    digest_hex: str
    iterations: int
    algorithm: str = "PBKDF2-HMAC-SHA256 (educational synthetic fixture)"


def create_fixture(secret: str, *, iterations: int = DEFAULT_PBKDF2_ITERATIONS) -> SyntheticFixture:
    """Create a salted fixture in memory; no device formats or hashes accepted."""
    if not secret or len(secret) > 256:
        raise ValueError("synthetic secret must be 1..256 characters")
    if not 10_000 <= iterations <= 1_000_000:
        raise ValueError("iterations must be 10000..1000000")
    salt = secrets.token_bytes(16)
    digest = hashlib.pbkdf2_hmac("sha256", secret.encode("utf-8"), salt, iterations)
    return SyntheticFixture(salt.hex(), digest.hex(), iterations)


def verify_fixture(candidate: str, fixture: SyntheticFixture) -> bool:
    """Check a user-supplied candidate against a lab-generated fixture."""
    if not isinstance(candidate, str) or len(candidate) > 256:
        return False
    computed = hashlib.pbkdf2_hmac(
        "sha256", candidate.encode("utf-8"), bytes.fromhex(fixture.salt_hex), fixture.iterations
    )
    return hmac.compare_digest(computed.hex(), fixture.digest_hex)


def run_policy_demo(
    *, failures: int = 7, policy: AuthPolicy | None = None
) -> dict[str, int | bool]:
    """Simulate failed attempts only; no candidate generation or guessing."""
    if not 0 <= failures <= 100:
        raise ValueError("failures must be 0..100")
    session = PolicySession(policy or AuthPolicy())
    for _ in range(failures):
        session.record_failure()
    return {
        "attempts_requested": failures,
        "failures_recorded": session.failures,
        "locked_out": session.locked,
        "lockout_threshold": session.policy.max_attempts,
    }
