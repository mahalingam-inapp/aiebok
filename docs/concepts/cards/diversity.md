# Diversity

## Core explanation

Diversity in context selection avoids redundant passages that waste tokens on repeated facts. Maximal marginal relevance is a common heuristic.

## Example

Three chunks saying the same PTO limit add no value; one plus related exceptions is better.

## Check your understanding

Compare unique fact coverage at fixed token budget with and without MMR selection.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Context Packing](../../concepts/cards/context-packing.md)
- [Deduplication](../../concepts/cards/deduplication.md)
- [Reciprocal Rank Fusion](../../concepts/cards/reciprocal-rank-fusion.md)
- [Rerankers](../../concepts/cards/rerankers.md)

## Related chapters

- [04 Ranking And Context Selection](../../books/06-knowledge-and-retrieval-systems/04-ranking-and-context-selection.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
