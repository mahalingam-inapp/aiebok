# Training Foundation Models

**Lesson ID:** `03-transformers-04`

## Objective

Study autoregressive, masked, and sequence-to-sequence objectives; data mixtures; scaling; checkpoints; and mixture-of-experts.

## Read

- Primary: [Training Foundation Models](../books/04-transformers-and-foundation-models/04-training-foundation-models.md)

## Core concepts

- [pretraining objectives](../concepts/cards/pretraining-objectives.md)
- [data mixtures](../concepts/cards/data-mixtures.md)
- [scaling laws](../concepts/cards/scaling-laws.md)

## Exercise

Use the demo's token and batch assumptions to estimate updates for a corpus twice as large. Mark which assumptions would break if many rows were duplicated.

## Practice

- [Run the matching lab](../labs/0404-training-foundation-models.md).

## Check yourself

1. A training corpus contains ten million rows but half are duplicate templates. Which figure would you report alongside the raw count?
2. Can a training objective alone guarantee the answer cites today's policy?
3. What should a fair comparison against retrieval hold fixed?

??? question "Answer guidance"
    1. Report unique or near-duplicate statistics and how the groups were detected.
    2. No. Verify against the current authoritative source and test whether the claim is supported.
    3. Use the same dated questions, expected answers, and evaluation rules.
