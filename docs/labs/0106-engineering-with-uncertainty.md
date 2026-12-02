# Lab 1.6 — Engineering with Uncertainty

## Objective

Double the cost of a missed urgent report. Recalculate the total cost at each threshold and identify which totals changed.

## Prerequisites

Book [Foundations of Intelligence](../books/01-foundations-of-intelligence/index.md), chapter 6.

## Run

```bash
python labs/0106-engineering-with-uncertainty/main.py
python -m pytest labs/0106-engineering-with-uncertainty/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. Which labeled examples are missed at threshold 0.70?
2. Why can't the zero cost at 0.50 prove this threshold will work elsewhere?
3. What evidence is needed for a manual-review route?

??? question "Answer guidance"
    1. The urgent report with score 0.61.
    2. The four cases are a small synthetic fixture used for comparison.
    3. Measure reviewer capacity, turnaround, and errors on cases sent to review.
