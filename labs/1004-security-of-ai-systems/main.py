"""Lab 10.4: Security of AI Systems"""

def change_record(proposal, permissions, records):
    record_id = proposal.get("record")
    if not isinstance(record_id, str) or not record_id:
        return "invalid"
    if record_id not in permissions:
        return "denied"
    records[record_id] = "reviewed"
    return "applied"

records = {"own": "pending", "other-team": "pending"}
assert change_record({"record": "other-team"}, {"own"}, records) == "denied"
assert records["other-team"] == "pending"
assert change_record({"record": ["own"]}, {"own"}, records) == "invalid"
assert change_record({"record": "own"}, {"own"}, records) == "applied"
print(records)
