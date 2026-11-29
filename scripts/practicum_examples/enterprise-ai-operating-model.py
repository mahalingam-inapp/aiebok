proposals = [
    {"id": "policy-help", "owner": "Support", "approved_data": True,
     "manual_route": True, "changes_payment": False, "minutes_saved": 100},
    {"id": "refund-approval", "owner": None, "approved_data": False,
     "manual_route": False, "changes_payment": True, "minutes_saved": 800},
]


def intake(proposal):
    blockers = [
        name for name, allowed in (
            ("missing owner", proposal["owner"]),
            ("unapproved data", proposal["approved_data"]),
            ("missing manual route", proposal["manual_route"]),
            ("high-impact action requires review", not proposal["changes_payment"]),
        )
        if not allowed
    ]
    return {"status": "review" if blockers else "pilot candidate", "blockers": blockers}


assert intake(proposals[0])["status"] == "pilot candidate"
assert intake(proposals[1])["status"] == "review"
assert intake({**proposals[1], "minutes_saved": 2000}) == intake(proposals[1])
for proposal in proposals:
    print(proposal["id"], intake(proposal))
# %%
catalog = {
    "desk-public-policy": {"team": "support", "kind": "approved_policy"},
    "claims-review": {"team": "claims", "kind": "approved_policy"},
}
approved_models = frozenset({"model-stable", "model-candidate"})


def route(trusted_team, model, source):
    record = catalog.get(source)
    if model not in approved_models:
        return {"outcome": "unapproved_model"}
    if record is None or record["team"] != trusted_team:
        return {"outcome": "source_denied"}
    return {"outcome": "allowed"}


assert route("support", "model-stable", "claims-review")["outcome"] == "source_denied"
assert route("support", "external-model", "desk-public-policy")["outcome"] == "unapproved_model"
assert route("support", "model-stable", "desk-public-policy")["outcome"] == "allowed"
print("Gateway trace fields", route("support", "model-stable", "desk-public-policy"))
# %%
def gate(results, release_revision, approved_revision, threshold=0.9):
    critical = [passed for is_critical, passed in results if is_critical]
    if not critical or not all(critical):
        return "hold: missing or failed critical coverage"
    if sum(passed for _, passed in results) / len(results) < threshold:
        return "hold: overall quality below threshold"
    if approved_revision != release_revision:
        return "hold: missing revision approval"
    return "eligible for reviewed rollout"


good = [(False, True)] * 11 + [(True, True)]
assert gate(good, "r2", "r1").startswith("hold")
assert gate(good, "r2", "r2") == "eligible for reviewed rollout"
print(gate(good[:-1] + [(True, False)], "r2", "r2"))
print(gate(good[:-1], "r2", "r2"))
# %%
cohorts = {
    "stable": {"eligible": 100, "attempted": 70, "verified": 60, "service_cost": 80, "review_minutes": 30},
    "candidate": {"eligible": 100, "attempted": 80, "verified": 75, "service_cost": 50, "review_minutes": 90},
}


def cost_per_verified(cohort, hourly_rate=60):
    labor = cohort["review_minutes"] * hourly_rate / 60
    return (cohort["service_cost"] + labor) / cohort["verified"] if cohort["verified"] else None


for name, cohort in cohorts.items():
    print(name, "adoption", cohort["attempted"] / cohort["eligible"],
          "cost per verified task", round(cost_per_verified(cohort), 2))
assert cost_per_verified(cohorts["candidate"]) > cost_per_verified(cohorts["stable"])
