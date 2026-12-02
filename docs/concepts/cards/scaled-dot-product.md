# Scaled Dot Product

## Core explanation

Scaled dot-product attention computes softmax(QKᵀ/√d)V, scaling dot products to stable gradients. It is the core operation inside transformer blocks.

## Example

Without scaling, large dimensions push softmax into near one-hot distributions and vanishing gradients.

## Check your understanding

Implement attention and verify gradient norms remain stable with versus without √d scaling.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Attention Masks](../../concepts/cards/attention-masks.md)
- [Keys](../../concepts/cards/keys.md)
- [Queries](../../concepts/cards/queries.md)
- [Values](../../concepts/cards/values.md)

## Related chapters

- [02 Attention](../../books/04-transformers-and-foundation-models/02-attention.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
