# Data Mixtures

## Core explanation

Data mixtures blend corpora—web, code, books, dialog—at tuned ratios during pretraining. Mixture proportions strongly affect capabilities and biases.

## Example

Over-weighting code improves programming but may hurt conversational tone.

## Check your understanding

Ablate one corpus slice from the mixture and measure task-specific eval deltas.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Checkpoints](../../concepts/cards/checkpoints.md)
- [Mixture Of Experts](../../concepts/cards/mixture-of-experts.md)
- [Pretraining Objectives](../../concepts/cards/pretraining-objectives.md)
- [Scaling Laws](../../concepts/cards/scaling-laws.md)

## Related chapters

- [04 Training Foundation Models](../../books/04-transformers-and-foundation-models/04-training-foundation-models.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
