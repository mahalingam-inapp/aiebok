"""Lab 6.5: RAG Generation and Citations"""

# Fixture of structured claims extracted from a single policy field.
source = {"id": "leave-v2", "section": "accrual_cap", "value": 240, "unit": "hours"}

def supported(claim, evidence):
    keys = ("id", "section", "value", "unit")
    return all(key in claim and claim[key] == evidence[key] for key in keys)

fixtures = [source, {**source, "value": 300}, {**source, "unit": "days"}]
assert [supported(claim, source) for claim in fixtures] == [True, False, False]
print([supported(claim, source) for claim in fixtures])
