# Retrieval

**Lesson ID:** `06-knowledge-systems-03`

## Objective

Compare lexical, dense, sparse, hybrid, filtered, multi-query, parent-child, and late-interaction retrieval.

## Read

- Primary: [Retrieval](../books/06-knowledge-and-retrieval-systems/03-retrieval.md)

## Core concepts

- [BM25](../concepts/cards/bm25.md)
- [dense retrieval](../concepts/cards/dense-retrieval.md)
- [hybrid search](../concepts/cards/hybrid-search.md)

## Exercise

Run the ranking fixture on an exact match and a paraphrase. Record the expected source and top result. Add a miss and compute the new recall at one across the queries.

## Practice

- [Run the matching lab](../labs/0603-retrieval.md).

## Check yourself

1. Why should exact policy-number queries be included alongside paraphrases?
2. What does recall at one mean for a query with one expected source?
3. How would you judge whether adding dense search helped?

??? question "Answer guidance"
    1. The two query styles test different retrieval strengths.
    2. It is one if the first result is the expected source, zero otherwise.
    3. Compare lexical, dense, and combined rankings on the same labeled queries and compare each query type separately.
