"""Input checks that keep the lab synthetic and bounded."""

from androidpincrack.exceptions import ValidationError


def validate_synthetic_secret(value: str) -> str:
    """Accept human-readable fixture text; reject empty/oversized inputs."""
    if not isinstance(value, str) or not value or len(value) > 256:
        raise ValidationError("Synthetic fixture value must contain 1..256 characters")
    return value


def reject_external_hash(value: str) -> None:
    """Prevent accidentally treating a supplied target digest as a lab fixture."""
    if len(value) >= 32 and all(c in "0123456789abcdefABCDEF" for c in value):
        raise ValidationError(
            "External credential hashes are not accepted; generate a synthetic fixture"
        )
