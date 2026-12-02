# Lab 6.3 — Retrieval

## Objective

Run the ranking fixture on an exact match and a paraphrase. Record the expected source and top result. Add a miss and compute the new recall at one across the queries.

## Prerequisites

Book [Knowledge and Retrieval Systems](../books/06-knowledge-and-retrieval-systems/index.md), chapter 3.

## Run

```bash
python labs/0603-retrieval/main.py
python -m pytest labs/0603-retrieval/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. Why should exact policy-number queries be included alongside paraphrases?
2. What does recall at one mean for a query with one expected source?
3. How would you judge whether adding dense search helped?

??? question "Answer guidance"
    1. The two query styles test different retrieval strengths.
    2. It is one if the first result is the expected source, zero otherwise.
    3. Compare lexical, dense, and combined rankings on the same labeled queries and compare each query type separately.
