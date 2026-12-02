# Lab 6.4 — Ranking and Context Selection

## Objective

Use ranking lists [A, B] and [B, C]. Calculate their fused scores using the workbook rule and verify the top result. Add a tie and describe how ordering is decided.

## Prerequisites

- Book 6: Knowledge and Retrieval Systems, chapter 4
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

1. Two documents tie on reciprocal rank fusion. Can their scores alone establish which comes first?
2. Does combining two ranked lists verify a passage against the question?
3. What is a useful check before packing two chunks from one document?

??? question "Answer guidance"
    1. No. Apply a stable tie-break and record it.
    2. No. Reranking can score query–passage relevance, and factual support needs a separate check.
    3. Check whether the chunks repeat the same evidence or support distinct necessary claims.
