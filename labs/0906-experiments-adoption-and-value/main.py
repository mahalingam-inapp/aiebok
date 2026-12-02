"""Lab 9.6: Experiments, Adoption, and Value"""

def release(metrics):
    reasons = []
    if metrics["missed_approval_rate"] > 0.01:
        reasons.append("approval errors")
    if metrics["pilot_group_success_delta"] < 0:
        reasons.append("pilot group regressed")
    return {"blocked": bool(reasons), "reasons": reasons}

candidate = {"time_saved": 0.15, "missed_approval_rate": 0.02,
             "pilot_group_success_delta": -0.05}
assert release(candidate)["blocked"]
assert not release({**candidate, "missed_approval_rate": 0, "pilot_group_success_delta": 0})["blocked"]
print(release(candidate))
