"""Lab 8.5: Multi-Agent Systems"""

def reconcile(reports):
    values = {}
    for source, field, value in reports:
        values.setdefault((source, field), set()).add(value)
    return {key: sorted(options) for key, options in values.items() if len(options) > 1}

reports = [("leave-v2", "cap", 240), ("expenses-v1", "cap", 500)]
assert not reconcile(reports)
reports.append(("leave-v2", "cap", 300))
assert reconcile(reports) == {("leave-v2", "cap"): [240, 300]}
print("conflicts requiring review", reconcile(reports))
