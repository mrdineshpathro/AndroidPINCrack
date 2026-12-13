import pytest

from androidpincrack.core.entropy import estimate_entropy
from androidpincrack.core.policies import AuthPolicy, PolicySession
from androidpincrack.core.simulator import create_fixture, run_policy_demo, verify_fixture
from androidpincrack.core.strength import analyze_strength
from androidpincrack.exceptions import ValidationError
from androidpincrack.laboratory.validation import reject_external_hash


def test_entropy_numeric():
    result = estimate_entropy("1234", alphabet_size=10)
    assert result.bits == 13.29 and result.length == 4


def test_strength_flags_obvious_patterns():
    result = analyze_strength("1111", is_pin=True)
    assert result.risk == "HIGH"
    assert any("identical" in finding for finding in result.findings)


def test_strength_validation():
    with pytest.raises(ValueError):
        analyze_strength("abcd", is_pin=True)
    with pytest.raises(ValueError):
        analyze_strength("x" * 257)


def test_synthetic_fixture_salted_and_verifies():
    first = create_fixture("only synthetic", iterations=10_000)
    second = create_fixture("only synthetic", iterations=10_000)
    assert first.salt_hex != second.salt_hex
    assert verify_fixture("only synthetic", first)
    assert not verify_fixture("wrong", first)


def test_policy_bounds_and_lockout():
    assert run_policy_demo(failures=4, policy=AuthPolicy(max_attempts=3))["locked_out"]
    with pytest.raises(ValueError):
        AuthPolicy(max_attempts=21)
    with pytest.raises(ValueError):
        run_policy_demo(failures=101)


def test_external_hash_rejected():
    with pytest.raises(ValidationError):
        reject_external_hash("a" * 40)


def test_session_reset():
    session = PolicySession(AuthPolicy(max_attempts=1))
    session.record_failure()
    assert session.locked
    session.reset()
    assert not session.locked and session.failures == 0
