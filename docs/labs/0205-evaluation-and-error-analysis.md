# Lab 2.5 — Evaluation and Error Analysis

## Objective

Use the demonstration's overall and group B counts. Model a lower cutoff by moving two group B false negatives to true positives and three true negatives to false positives. Update both group B and overall counts, then recompute precision and recall.

## Prerequisites

Book [Machine Learning Systems](../books/02-machine-learning-systems/index.md), chapter 5.

## Run

```bash
python labs/0205-evaluation-and-error-analysis/main.py
python -m pytest labs/0205-evaluation-and-error-analysis/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. In a group of 20 urgent reports, a classifier finds 15. What is recall for that group?
2. If reports scored near 0.8 turn out urgent only half the time, what problem does that show?
3. What would lowering the threshold generally do to misses and false alarms on the same cases?

??? question "Answer guidance"
    1. 15 divided by 20, or 75%.
    2. The scores overestimate the observed event rate in that group.
    3. It can recover missed urgent reports and can raise false alarms. Recount both at the new threshold.
