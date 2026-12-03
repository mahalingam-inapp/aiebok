"""Lab 3.5: Similarity and Vector Search"""

from math import hypot

def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b, strict=True))
    lengths = hypot(*a) * hypot(*b)
    return dot / lengths if lengths else None

def rank(query, records, team):
    scored = []
    for source, (vector, audience) in records.items():
        if team in audience and (score := cosine(query, vector)) is not None:
            scored.append((source, score))
    return sorted(scored, key=lambda row: (-row[1], row[0]))

query = (0.2, 0.9, 0.1)
records = {
    "leave": ((0.3, 0.8, 0.0), {"staff"}),
    "expense": ((0.9, 0.1, 0.2), {"staff"}),
    "payroll": (query, {"payroll"}),
    "empty": ((0, 0, 0), {"staff"}),
}
assert cosine(query, (0, 0, 0)) is None
assert [source for source, _ in rank(query, records, "staff")] == ["leave", "expense"]
assert rank(query, records, "payroll")[0][0] == "payroll"
print("Staff ranking:", rank(query, records, "staff"))
