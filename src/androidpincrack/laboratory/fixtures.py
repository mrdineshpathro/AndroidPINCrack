"""Factories for application-generated synthetic data."""

from androidpincrack.core.simulator import SyntheticFixture, create_fixture
from androidpincrack.laboratory.validation import validate_synthetic_secret


def synthetic_fixture(secret: str) -> SyntheticFixture:
    """Create a fixture only from explicit lab-supplied synthetic text."""
    return create_fixture(validate_synthetic_secret(secret))
