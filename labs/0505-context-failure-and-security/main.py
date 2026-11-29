"""Lab 5.5: Context Failure and Security"""

def assemble(system, passage):
    return {"system": system, "untrusted_evidence": passage}

def authorize_action(requested, allowed_actions):
    return requested in allowed_actions

context = assemble("Look up the current policy.", "Unreviewed notes from an imported document.")
proposed_action = "change_policy"
assert not authorize_action(proposed_action, {"read_policy"})
print("context fields", sorted(context), "action authorized", False)
