"""Lab 5.2: Structured Generation"""

from math import isfinite

def validate(payload):
    if not isinstance(payload, dict) or set(payload) != {"total"}:
        return False
    total = payload["total"]
    return type(total) in (int, float) and isfinite(total)

cases = [(12.5, True), ("12.50", False), (True, False), (float("inf"), False)]
for total, expected in cases:
    assert validate({"total": total}) == expected
assert not validate({"total": 12.5, "unexpected": 1})
print("validated", len(cases) + 1, "cases")
