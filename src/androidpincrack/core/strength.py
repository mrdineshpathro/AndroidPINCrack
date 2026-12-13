"""Local, non-persistent credential-strength assessment."""

from dataclasses import asdict, dataclass

from androidpincrack.core.entropy import estimate_entropy


@dataclass(frozen=True)
class StrengthResult:
    length: int
    entropy_bits_estimate: float
    risk: str
    findings: tuple[str, ...]
    recommendations: tuple[str, ...]
    character_classes: int

    def to_dict(self) -> dict[str, object]:
        return asdict(self)


def analyze_strength(
    secret: str, *, is_pin: bool = False, min_length: int | None = None
) -> StrengthResult:
    """Analyze a value in memory only. Callers must not log or persist input."""
    if not isinstance(secret, str) or not secret:
        raise ValueError("credential must be a non-empty string")
    if len(secret) > 256:
        raise ValueError("credential exceeds 256 characters")
    if is_pin and not secret.isdigit():
        raise ValueError("PIN analysis accepts digits only")
    classes = (
        1
        if is_pin
        else sum(
            (
                any(c.islower() for c in secret),
                any(c.isupper() for c in secret),
                any(c.isdigit() for c in secret),
                any(not c.isalnum() for c in secret),
            )
        )
    )
    alphabet = 10 if is_pin else None
    entropy = estimate_entropy(secret, alphabet_size=alphabet)
    required = min_length if min_length is not None else (6 if is_pin else 12)
    findings: list[str] = []
    suggestions: list[str] = []
    if len(secret) < required:
        findings.append(f"Shorter than the configured minimum ({required}).")
        suggestions.append(f"Use at least {required} characters.")
    if len(set(secret)) == 1:
        findings.append("Every character is identical.")
    steps = [
        ord(right.lower()) - ord(left.lower())
        for left, right in zip(secret, secret[1:], strict=False)
    ]
    if len(secret) >= 3 and all(step == 1 for step in steps):
        findings.append("Credential is a simple ascending sequence.")
    elif len(secret) >= 3 and all(step == -1 for step in steps):
        findings.append("Credential is a simple descending sequence.")
    if any(secret[i] == secret[i - 1] == secret[i - 2] for i in range(2, len(secret))):
        findings.append("Contains a run of three or more repeated characters.")
    if classes < (2 if is_pin else 3):
        findings.append("Uses limited character diversity.")
    if entropy.bits < 20:
        risk = "HIGH"
    elif entropy.bits < 40:
        risk = "MODERATE"
    else:
        risk = "LOWER"
    if not suggestions:
        suggestions.extend(
            [
                "Prefer a unique credential not reused elsewhere.",
                "Use a long randomly generated value where policy allows.",
            ]
        )
    return StrengthResult(
        len(secret), entropy.bits, risk, tuple(findings), tuple(suggestions), classes
    )
