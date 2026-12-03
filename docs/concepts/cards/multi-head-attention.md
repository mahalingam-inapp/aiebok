# Multi Head Attention

## Core explanation

Multi-head attention runs several attention operations in parallel with separate projections, letting different heads capture diverse relations. Multiple heads allow different weighting patterns. Which patterns are learned depends on the task and weights.

## Example

One head may track syntax; another tracks coreference in the same layer.

## Check your understanding

Ablate heads individually and measure perplexity or task metric impact per head.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Layer Normalization](../../concepts/cards/layer-normalization.md)
- [Mlp Blocks](../../concepts/cards/mlp-blocks.md)
- [Position](../../concepts/cards/position.md)
- [Residual Connections](../../concepts/cards/residual-connections.md)

## Related chapters

- [03 The Transformer Block](../../books/04-transformers-and-foundation-models/03-the-transformer-block.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
