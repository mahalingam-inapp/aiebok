# Lab 1.4 — The Mathematics Engineers Need

## Objective

Double vector A while holding Q fixed. Calculate dot product and cosine, then confirm both in Python.

## Prerequisites

- Book 1: Foundations of Intelligence, chapter 4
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

1. Calculate the dot product of Q = (2, 1) and A = (2, 0).
2. What happens to cosine when A is doubled?
3. What happens for a zero vector?

??? question "Answer guidance"
    1. 4.
    2. The direction stays the same, so the cosine is unchanged.
    3. There is no direction, so return a missing similarity.
