# Values

## Core explanation

Values carry the content aggregated by attention weights—what actually flows between positions. Weighted sums of values update each position's representation.

## Example

Attending to a verb's value brings predicate information into the subject's representation.

## Check your understanding

Compare hidden states with and without value projection on a toy attention module.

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
- [Scaled Dot Product](../../concepts/cards/scaled-dot-product.md)

## Related chapters

- [02 Attention](../../books/04-transformers-and-foundation-models/02-attention.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
