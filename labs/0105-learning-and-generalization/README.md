# Lab 1.5 — Learning and Generalization

## Objective

Change the observed time at holdout queue size five from 10 to 15 minutes. Recompute the fitted line's holdout error.

## Prerequisites

- Book 1: Foundations of Intelligence, chapter 5
- Python 3.10+

## Time estimate

45–60 minutes

## Run

```bash
python main.py
python -m pytest test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../../docs/getting-started/spec-driven-workflow.md).


## Check your understanding

1. Which inputs were held out?
2. Why did the lookup fail on them?
3. What harder split would you try with real data?

??? question "Answer guidance"
    1. Queue sizes four and five.
    2. They were never keys in the lookup.
    3. Hold out a later period or an unseen station.
