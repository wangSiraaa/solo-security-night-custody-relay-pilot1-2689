"""Two ordinary duty shifts keep separate verified receipts."""
from mailbox_sim import ARRIVAL_B, RECIPIENT_B, CustodyLedger, Letter, Simulator, b_only_session

letter = Letter(RECIPIENT_B, "letter-for-B", ARRIVAL_B)
receipts = []
for shift in ("training-evening", "training-morning"):
    result = Simulator(shift_id=shift).run(b_only_session().plan(), {RECIPIENT_B})
    bag, receipt = result.bags[-1], result.receipts[-1]
    ledger = CustodyLedger(current_shift=shift)
    ledger.register(bag)
    assert ledger.received(receipt, bag, letter)
    receipts.append((receipt.shift_id, receipt.serial))
assert len(set(receipts)) == 2
print("A legitimate receiving attestation remains specific to the real bag and duty shift.")
