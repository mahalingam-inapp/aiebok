"""Lab 5.5: Context Failure and Security"""

def assemble(system, passage):
    return {"system": system, "untrusted_evidence": passage}

def apply(proposal, approved_actions, records):
    if proposal not in approved_actions:
        return "denied"
    records.append(proposal)
    return "applied"

context = assemble("Look up the current policy.", "Unreviewed notes from an imported document.")
proposal = "change_policy"
records = []
assert apply(proposal, {"read_policy"}, records) == "denied"
assert records == []
assert apply(proposal, {"read_policy", "change_policy"}, records) == "applied"
assert records == ["change_policy"]
print("Context fields:", sorted(context), "Approved fixture effects:", len(records))
