"""Two normal delivery windows do not reveal where real letters were sent."""
from mailbox_sim import RECIPIENT_A, RECIPIENT_B, alternate_session

report = alternate_session().replay()
assert report.corridor_identical
assert len({tuple(log) for log in report.corridors.values()}) == 1
both = frozenset({RECIPIENT_A, RECIPIENT_B})
assert report.outcome(both, RECIPIENT_A).deadline_met
assert report.outcome(both, RECIPIENT_B).deadline_met
print("The fixed corridor observation is invariant and the two genuine letters both arrive.")
