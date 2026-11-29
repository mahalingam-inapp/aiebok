"""Lab 7.2: Planning"""

steps = {"fetch_US": [], "fetch_CA": [], "compare": ["fetch_US", "fetch_CA"], "draft": ["compare"]}

def valid_plan(plan):
    completed = set()
    for step in plan:
        if step not in steps or step in completed or not set(steps[step]) <= completed:
            return False
        completed.add(step)
    return completed == set(steps)

assert not valid_plan(["compare", "fetch_US", "fetch_CA", "draft"])
assert not valid_plan(["fetch_US"])
assert valid_plan(["fetch_CA", "fetch_US", "compare", "draft"])
print("order and completeness checks passed")
