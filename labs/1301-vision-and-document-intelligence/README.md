# Lab 13.1 — Vision and Document Intelligence

## Objective

Use a synthetic two-row table and extract one amount with a page and region. Add a wrong-row fixture and show how a reviewer detects it.

## Prerequisites

- Book 13: Multimodal and Frontier Systems, chapter 1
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

1. An OCR transcript includes 75 and 45 from adjacent table rows. What additional information distinguishes them?
2. Why preserve page and bounding information in an extracted record?
3. What should the pipeline do with a low-confidence amount?

??? question "Answer guidance"
    1. Preserve row, column, and associated field labels.
    2. A reviewer can locate the original evidence and detect layout errors.
    3. Route it for review and include the source location without silently asserting the value.
