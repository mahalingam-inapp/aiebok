# Lab 1.1 — What Intelligence Means

## Objective

Add an all-clear and a routine message. Predict the routes, then compare them with the dispatcher's labels.

## Prerequisites

Book [Foundations of Intelligence](../books/01-foundations-of-intelligence/index.md), chapter 1.

## Run

```bash
python labs/0101-what-intelligence-means/main.py
python -m pytest labs/0101-what-intelligence-means/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. What action does the baseline choose for a report containing outage?
2. Why is the correction misrouted?
3. What simple baseline should a replacement beat?

??? question "Answer guidance"
    1. It routes the report to inspection.
    2. The word set lost negation.
    3. Use the fixed keyword rule and compare on the same labeled reports.
