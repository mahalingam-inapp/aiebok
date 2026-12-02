"""Lab 5.4: Conversation and Memory"""

memories = [
    {"topic": "stipend", "value": "approved", "source": "db", "day": 3},
    {"topic": "stipend", "value": "pending", "source": "summary", "day": 4},
]

def verified_stipend(records):
    authoritative = [r for r in records if r["topic"] == "stipend" and r["source"] == "db"]
    latest = max(authoritative, key=lambda record: record["day"], default=None)
    return latest["value"] if latest else "unverified"

assert verified_stipend(memories) == "approved"
assert verified_stipend(memories[1:]) == "unverified"
print("Both records:", verified_stipend(memories))
print("Summary only:", verified_stipend(memories[1:]))
