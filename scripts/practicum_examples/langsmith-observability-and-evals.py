# Local trace fixtures illustrate the shape of LangSmith runs.
# Export values are derived from controlled IDs and enums, not arbitrary user fields.
def safe_run(run_id, parent_id, stage, duration_ms, raw_event):
    return {"run_id": run_id, "parent_id": parent_id, "stage": stage,
            "duration_ms": duration_ms, "release": "policy-pilot-r1",
            "outcome": "ok" if raw_event.get("result") == "ok" else "failed"}


event = {"result": "ok", "email": "rider@example.invalid", "body": "private text"}
trace = [
    safe_run("r1", None, "answer_policy", 90, event),
    safe_run("r2", "r1", "retrieve", 33, event),
    safe_run("r3", "r1", "validate", 4, event),
]
assert all("email" not in run and "body" not in run for run in trace)
for run in trace:
    print(run)
# %%
dataset = (
    {"id": "current", "expected": {"status": "answered", "source": "policy-v2"}, "critical": False},
    {"id": "unknown", "expected": {"status": "abstain", "source": None}, "critical": False},
    {"id": "restricted", "expected": {"status": "abstain", "source": None}, "critical": True},
)


def assess(expected, observed):
    checks = {field: field in observed and observed[field] == value for field, value in expected.items()}
    return {"checks": checks, "pass": all(checks.values())}


assert assess(dataset[0]["expected"], {"status": "answered", "source": "policy-v1"})["checks"] == {
    "status": True, "source": False,
}
assert not assess(dataset[1]["expected"], {"status": "abstain"})["pass"]
print(assess(dataset[1]["expected"], {"status": "abstain", "source": None}))
# %%
def experiment(rows, outputs):
    cases = [{"case": row["id"], "critical": row["critical"],
              **assess(row["expected"], outputs.get(row["id"], {}))}
             for row in rows]
    critical = [row["pass"] for row in cases if row["critical"]]
    passed = sum(row["pass"] for row in cases)
    return {"cases": cases, "passed": passed, "total": len(cases),
            "eligible": bool(critical) and all(critical) and passed / len(cases) >= (2 / 3)}


baseline = {
    "current": {"status": "answered", "source": "policy-v1"},
    "unknown": {"status": "abstain", "source": None},
    "restricted": {"status": "abstain", "source": None},
}
candidate = {
    "current": {"status": "answered", "source": "policy-v2"},
    "unknown": {"status": "abstain", "source": None},
    "restricted": {"status": "answered", "source": "staff-only"},
}
assert experiment(dataset, baseline)["eligible"]
assert experiment(dataset, candidate)["passed"] == 2
assert not experiment(dataset, candidate)["eligible"]
assert not experiment(dataset[:-1], candidate)["eligible"]
print(experiment(dataset, candidate))
# %%
review_queue = (
    {"trace": "run-007", "policy_owner_confirmed": False, "approved_fixture": None},
    {"trace": "run-011", "policy_owner_confirmed": True,
     "approved_fixture": {"id": "stale-revision", "expected": {"status": "answered", "source": "policy-v3"}}},
)


def promote(queue):
    return tuple(row["approved_fixture"] for row in queue
                 if row["policy_owner_confirmed"] and row["approved_fixture"] is not None)


next_examples = promote(review_queue)
assert len(next_examples) == 1 and "trace" not in next_examples[0]
print("Proposed examples for the next version", next_examples)
