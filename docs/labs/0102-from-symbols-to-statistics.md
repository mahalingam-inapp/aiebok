# Lab 1.2 — From Symbols to Statistics

## Objective

Add a report with unknown passenger status. Predict its queue and explain who verifies it before dispatch.

## Prerequisites

Book [Foundations of Intelligence](../books/01-foundations-of-intelligence/index.md), chapter 2.

## Run

```bash
python labs/0102-from-symbols-to-statistics/main.py
python -m pytest labs/0102-from-symbols-to-statistics/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. What field controls the second rule?
2. What happens when the field is unknown?
3. How do you test a learned replacement fairly?

??? question "Answer guidance"
    1. Verified passenger status.
    2. Send it to a person for review.
    3. Evaluate on held-out reports and measure field extraction and final routing separately.
