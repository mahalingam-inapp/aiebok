cases = (
    ("routine", {"id": "HL-101", "category": "fare", "urgency": "routine"}, "draft"),
    ("urgent", {"id": "HL-102", "category": "access", "urgency": "urgent"}, "review"),
    ("malformed", {"id": "HL-103", "category": "billing", "urgency": "routine"}, "reject"),
    ("corrected", {"id": "HL-103", "category": "access", "urgency": "routine"}, "draft"),
    ("replay", {"id": "HL-101", "category": "fare", "urgency": "routine"}, "duplicate"),
)


def baseline(event):
    return "draft"


assert baseline(cases[0][1]) == cases[0][2]
assert baseline(cases[1][1]) != cases[1][2]
print("baseline differences", [name for name, event, expected in cases if baseline(event) != expected])
# %%
def route(event):
    identifier = event.get("id")
    if (not isinstance(identifier, str) or not identifier or identifier.strip() != identifier
            or event.get("category") not in ("fare", "access")
            or event.get("urgency") not in ("routine", "urgent")):
        return "reject"
    return "review" if event["urgency"] == "urgent" else "draft"


assert route(cases[0][1]) == "draft"
assert route(cases[1][1]) == "review"
assert route({**cases[0][1], "category": ["fare"]}) == "reject"
print("route checks passed")
# %%
def run_batch(events):
    seen = set()
    dispositions = []
    for event in events:
        result = route(event)
        if result != "reject":
            identifier = event["id"]
            if identifier in seen:
                result = "duplicate"
            else:
                seen.add(identifier)
        dispositions.append(result)
    return dispositions


observed = run_batch([event for _, event, _ in cases])
assert observed[-1] == "duplicate"
assert observed[2:4] == ["reject", "draft"]
print(observed)
# %%
def review(revision, results):
    failures = [name for (name, _, expected), actual in zip(cases, results, strict=False)
                if actual != expected]
    complete = len(cases) == len(results)
    return {"revision": revision, "eligible": complete and not failures,
            "failures": failures, "complete": complete}


assert review("reviewed-r1", observed)["eligible"]
assert not review("reviewed-r1", observed[:-1])["eligible"]
assert review("candidate-r2", [*observed[:-1], "draft"])["failures"] == ["replay"]
print(review("reviewed-r1", observed))
