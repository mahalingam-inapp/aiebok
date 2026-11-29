"""Lab 10.3: Evaluation by System Stage"""

cases = [
    {"id": "scope", "retrieved": False, "grounded": False, "valid": False},
    {"id": "source", "retrieved": True, "grounded": False, "valid": False},
    {"id": "schema", "retrieved": True, "grounded": True, "valid": False},
]
stages = ("retrieved", "grounded", "valid")
location = {row["id"]: next((stage for stage in stages if not row[stage]), None) for row in cases}
assert location == {"scope": "retrieved", "source": "grounded", "schema": "valid"}
print("first failing stage per case", location)
