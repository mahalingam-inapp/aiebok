"""Lab 2.6: The ML Lifecycle"""

required = {"income", "debt"}

def check_required(row):
    return sorted(field for field in required if row.get(field) is None)

records = [
    {"income": 42000, "debt": 1200},
    {"income": None, "debt": 1200},
]
for record in records:
    missing = check_required(record)
    print({"missing": missing, "action": "hold request" if missing else "serve"})
assert check_required(records[0]) == []
assert check_required(records[1]) == ["income"]
