# Keys

## Core explanation

Keys are attention projections indexed for lookup—compatible queries receive high weights. Together with values they implement content-addressable memory over sequences.

## Example

A pronoun's query should match keys at its antecedent position for correct coreference routing.

## Check your understanding

Mask illegal keys and confirm attention mass stays on permitted positions only.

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
- [Queries](../../concepts/cards/queries.md)
- [Scaled Dot Product](../../concepts/cards/scaled-dot-product.md)
- [Values](../../concepts/cards/values.md)

## Related chapters

- [02 Attention](../../books/04-transformers-and-foundation-models/02-attention.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
