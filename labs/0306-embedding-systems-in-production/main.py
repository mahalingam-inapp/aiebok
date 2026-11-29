"""Lab 3.6: Embedding Systems in Production"""

cases = [
    ("en", "leave-en", {"v1": ["leave-en"], "v2": ["expense-en"]}),
    ("fr", "leave-fr", {"v1": ["expense-fr"], "v2": ["leave-fr"]}),
]

for cohort in sorted({row[0] for row in cases}):
    rows = [row for row in cases if row[0] == cohort]
    recall_at_1 = {
        version: sum(ranked[version][:1] == [expected] for _, expected, ranked in rows) / len(rows)
        for version in ("v1", "v2")
    }
    print(cohort, recall_at_1)
