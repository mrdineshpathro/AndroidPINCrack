"""Bounded authentication policy simulation."""

from dataclasses import dataclass


@dataclass(frozen=True)
class AuthPolicy:
    max_attempts: int = 5
    lockout_seconds: int = 30
    minimum_pin_length: int = 6

    def __post_init__(self) -> None:
        if not 1 <= self.max_attempts <= 20:
            raise ValueError("max_attempts must be 1..20")
        if not 1 <= self.lockout_seconds <= 86_400:
            raise ValueError("lockout_seconds must be 1..86400")
        if not 4 <= self.minimum_pin_length <= 16:
            raise ValueError("minimum_pin_length must be 4..16")


@dataclass
class PolicySession:
    policy: AuthPolicy
    failures: int = 0
    locked: bool = False

    def record_failure(self) -> bool:
        """Record one simulated failure; return whether locked out."""
        if self.locked:
            return True
        self.failures += 1
        self.locked = self.failures >= self.policy.max_attempts
        return self.locked

    def reset(self) -> None:
        self.failures, self.locked = 0, False
