# Lab 1.3 — Search, Planning, and Decisions

## Objective

Keep the gate locked and lower the Detour travel time to 9 minutes. Predict and check the chosen route. Compare hop count with travel time.

## Prerequisites

Book [Foundations of Intelligence](../books/01-foundations-of-intelligence/index.md), chapter 3.

## Run

```bash
python labs/0103-search-planning-and-decisions/main.py
python -m pytest labs/0103-search-planning-and-decisions/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. Which route wins when the gate is locked and minutes are the objective?
2. Why does the shortest-hop route differ?
3. What result should a disconnected graph return?

??? question "Answer guidance"
    1. Ramp–Passage, at 10 minutes.
    2. Detour has fewer edges but a larger total cost.
    3. No route, so the caller can seek an alternative.
