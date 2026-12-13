"""A small in-memory synthetic lab example; never load device data here."""

from androidpincrack.core.policies import AuthPolicy
from androidpincrack.core.simulator import create_fixture, run_policy_demo, verify_fixture

sample = "synthetic classroom PIN"
fixture = create_fixture(sample)
print("Fixture algorithm:", fixture.algorithm)
print("Correct synthetic candidate accepted:", verify_fixture(sample, fixture))
print("Policy simulation:", run_policy_demo(failures=6, policy=AuthPolicy(max_attempts=4)))
