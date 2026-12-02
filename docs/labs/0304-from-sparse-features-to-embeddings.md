# Lab 3.4 — From Sparse Features to Embeddings

## Objective

Add a third document containing the rare term to the toy corpus. Compare its weight before and after. Keep raw term count in the comparison.

## Prerequisites

Book [Language and Representation](../books/03-language-and-representation/index.md), chapter 4.

## Run

```bash
python labs/0304-from-sparse-features-to-embeddings/main.py
python -m pytest labs/0304-from-sparse-features-to-embeddings/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. In the toy score, allowance is 3.405 and deadlines is 1.0. Which term has more weight?
2. A query uses a synonym absent from the source. What happens to a pure term-overlap score for that term?
3. Which additional test would guard against losing exact identifiers when adding dense retrieval?

??? question "Answer guidance"
    1. Allowance.
    2. That term contributes no exact overlap.
    3. Add queries containing exact policy or ticket IDs and compare top-rank correctness against the lexical baseline.
