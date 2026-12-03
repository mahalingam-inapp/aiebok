# Residual Connections

## Core explanation

Residual connections add layer inputs to outputs, easing gradient flow through deep stacks. They let layers learn incremental refinements instead of full remappings.

## Example

Transformer blocks compute attention(x) + x rather than attention(x) alone.

## Check your understanding

Train depth-12 with and without residuals and compare convergence speed.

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
- [Multi Head Attention](../../concepts/cards/multi-head-attention.md)
- [Position](../../concepts/cards/position.md)

## Related chapters

- [03 The Transformer Block](../../books/04-transformers-and-foundation-models/03-the-transformer-block.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
