# Similarity and Vector Search

**Lesson ID:** `02-language-representation-05`

## Objective

Connect distance metrics, normalization, nearest neighbors, approximate indexes, clustering, filtering, and ranking.

## Read

- Primary: [Similarity and Vector Search](../books/03-language-and-representation/05-similarity-and-vector-search.md)

## Core concepts

- [dot product](../concepts/cards/dot-product.md)
- [cosine similarity](../concepts/cards/cosine-similarity.md)
- [nearest neighbors](../concepts/cards/nearest-neighbors.md)

## Exercise

Run the dense ranking. Add a highly similar candidate from the wrong team and write a test that excludes it before choosing the top allowed result.

## Practice

- [Run the matching lab](../labs/0305-similarity-and-vector-search.md).

## Check yourself

1. The dense example puts leave ahead of expense. Does that establish the leave record is authorized?
2. Where would you enforce an explicit department restriction?
3. What comparison would isolate an approximate index's missed neighbors?

??? question "Answer guidance"
    1. No. The example ranks vectors by similarity.
    2. Apply the restriction at the retrieval boundary and confirm restricted content cannot reach generation.
    3. Compare approximate results with exact nearest neighbors using the same vectors, metric, and allowed corpus.
