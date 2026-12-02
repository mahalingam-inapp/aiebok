# From Sparse Features to Embeddings

**Lesson ID:** `02-language-representation-04`

## Objective

Move from one-hot vectors, n-grams, TF–IDF, and BM25 to learned dense representations.

## Read

- Primary: [From Sparse Features to Embeddings](../books/03-language-and-representation/04-from-sparse-features-to-embeddings.md)

## Core concepts

- [one-hot vectors](../concepts/cards/one-hot-vectors.md)
- [TF–IDF](../concepts/cards/tf-idf.md)
- [BM25](../concepts/cards/bm25.md)

## Exercise

Add a third document containing the rare term to the toy corpus. Compare its weight before and after. Keep raw term count in the comparison.

## Practice

- [Run the matching lab](../labs/0304-from-sparse-features-to-embeddings.md).

## Check yourself

1. In the toy score, allowance is 3.405 and deadlines is 1.0. Which term has more weight?
2. A query uses a synonym absent from the source. What happens to a pure term-overlap score for that term?
3. Which additional test would guard against losing exact identifiers when adding dense retrieval?

??? question "Answer guidance"
    1. Allowance.
    2. That term contributes no exact overlap.
    3. Add queries containing exact policy or ticket IDs and compare top-rank correctness against the lexical baseline.
