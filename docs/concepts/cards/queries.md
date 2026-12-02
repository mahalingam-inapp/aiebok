# Queries

## Core explanation

In attention, queries represent what information a position seeks from other positions. They are learned projections of hidden states, not user search queries.

## Example

Each decoder token issues a query vector to attend over encoder keys during translation.

## Check your understanding

Visualize query-key dot products and verify peak weights align with alignments.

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
- [Scaled Dot Product](../../concepts/cards/scaled-dot-product.md)
- [Values](../../concepts/cards/values.md)

## Related chapters

- [02 Attention](../../books/04-transformers-and-foundation-models/02-attention.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
