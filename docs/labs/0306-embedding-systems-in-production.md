# Lab 3.6 — Embedding Systems in Production

## Objective

Keep the English and French examples as separate test groups. Add one plausible but wrong answer and compare the two versions on both groups.

## Prerequisites

Book [Language and Representation](../books/03-language-and-representation/index.md), chapter 6.

## Run

```bash
python labs/0306-embedding-systems-in-production/main.py
python -m pytest labs/0306-embedding-systems-in-production/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. Version 1 passes English and fails French. Version 2 reverses those results. Which passes both cohorts?
2. Can queries encoded with version 2 safely use version 1 vectors just because the dimensions match?
3. What must an embedding rollback restore?

??? question "Answer guidance"
    1. Neither. A pooled average hides the language trade-off.
    2. Equal dimensions do not establish that the models use the same vector space.
    3. Restore a compatible query encoder, document index, and retrieval configuration together.
