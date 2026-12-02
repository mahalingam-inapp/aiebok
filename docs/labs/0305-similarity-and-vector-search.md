# Lab 3.5 — Similarity and Vector Search

## Objective

Run the dense ranking. Add a highly similar candidate from the wrong team and write a test that excludes it before choosing the top allowed result.

## Prerequisites

Book [Language and Representation](../books/03-language-and-representation/index.md), chapter 5.

## Run

```bash
python labs/0305-similarity-and-vector-search/main.py
python -m pytest labs/0305-similarity-and-vector-search/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. The dense example puts leave ahead of expense. Does that establish the leave record is authorized?
2. Where would you enforce an explicit department restriction?
3. What comparison would isolate an approximate index's missed neighbors?

??? question "Answer guidance"
    1. No. The example ranks vectors by similarity.
    2. Apply the restriction at the retrieval boundary and confirm restricted content cannot reach generation.
    3. Compare approximate results with exact nearest neighbors using the same vectors, metric, and allowed corpus.
