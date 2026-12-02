# Ranking and Context Selection

**Lesson ID:** `06-knowledge-systems-04`

## Objective

Use fusion, reranking, diversity, deduplication, compression, and token-aware packing.

## Read

- Primary: [Ranking and Context Selection](../books/06-knowledge-and-retrieval-systems/04-ranking-and-context-selection.md)

## Core concepts

- [reciprocal rank fusion](../concepts/cards/reciprocal-rank-fusion.md)
- [rerankers](../concepts/cards/rerankers.md)
- [diversity](../concepts/cards/diversity.md)

## Exercise

Use ranking lists [A, B] and [B, C]. Calculate their fused scores using the workbook rule and verify the top result. Add a tie and describe how ordering is decided.

## Practice

- [Run the matching lab](../labs/0604-ranking-and-context-selection.md).

## Check yourself

1. Two documents tie on reciprocal rank fusion. Can their scores alone establish which comes first?
2. Does combining two ranked lists verify a passage against the question?
3. What is a useful check before packing two chunks from one document?

??? question "Answer guidance"
    1. No. Apply a stable tie-break and record it.
    2. No. Reranking can score query–passage relevance, and factual support needs a separate check.
    3. Check whether the chunks repeat the same evidence or support distinct necessary claims.
