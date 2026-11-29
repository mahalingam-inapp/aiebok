"""Lab 6.3: Retrieval"""

documents = {"a": "pto accrual cap is 240 hours", "b": "leave policy overview"}
query = set("pto cap".split())
scores = {name: len(query & set(text.split())) for name, text in documents.items()}
ranked = sorted(scores, key=lambda name: (-scores[name], name))
gold = {"a"}
assert set(ranked[:1]) & gold
print("word overlap rankings", ranked, "recall at 1", len(set(ranked[:1]) & gold) / len(gold))
