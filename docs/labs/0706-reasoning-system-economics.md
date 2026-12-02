# Lab 7.6 — Reasoning-System Economics

## Objective

Compare the fixture's cost and quality for the two routes. Choose a maximum budget and write down when unresolved cases should pass to review.

## Prerequisites

Book [Reasoning and Tool Use](../books/07-reasoning-and-tool-use/index.md), chapter 6.

## Run

```bash
python labs/0706-reasoning-system-economics/main.py
python -m pytest labs/0706-reasoning-system-economics/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. The fixture reports quality 0.78 at cost 1 and 0.86 at cost 3. What does the higher-cost policy buy in this comparison?
2. Which cohort would you inspect before escalating every case?
3. What should happen when the verifier times out?

??? question "Answer guidance"
    1. An increase of 0.08 in fixture quality for two additional cost units.
    2. Separate difficult cases that may gain from easy cases that already pass under the cheaper policy.
    3. Stop at the deadline and use the approved fallback or return unresolved.
