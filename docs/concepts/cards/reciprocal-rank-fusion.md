# Reciprocal Rank Fusion

## Core explanation

Reciprocal rank fusion merges ranked lists by summing 1/(k + rank) per document across retrievers.

## Example

A document ranked third lexically and second densely outscores a single-list winner.

## Check your understanding

Fuse two hand-built rankings and verify the dual-high document gets top fused score.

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
- [Diversity](../../concepts/cards/diversity.md)
- [Rerankers](../../concepts/cards/rerankers.md)

## Related chapters

- [04 Ranking And Context Selection](../../books/06-knowledge-and-retrieval-systems/04-ranking-and-context-selection.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
