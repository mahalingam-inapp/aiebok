# Lab 11.3 — Dataset Engineering

## Objective

Find the overlapping case ID in the sample data. Add a copy with a new ID and devise a split that keeps the two records together.

## Prerequisites

- Book 11: Training, Serving, and AI Operations, chapter 3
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

1. Case 103 appears in training and evaluation. What must change before an honest evaluation?
2. Can unique IDs alone rule out leakage?
3. Why group records before splitting?

??? question "Answer guidance"
    1. Remove contamination and rerun on a split that the training process has not seen.
    2. No. Copies can have different IDs.
    3. It keeps near duplicates and records from the same underlying case on one side of the split.
