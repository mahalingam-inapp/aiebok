# Scaling Laws

## Core explanation

Scaling laws relate model size, data, and compute to predictable loss improvements—guiding budget allocation. They are approximate and domain-dependent.

## Example

Doubling parameters may yield diminishing returns if data quality does not scale similarly.

## Check your understanding

Fit a loss-versus-compute curve on three model sizes and extrapolate budget for target loss.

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
- [Data Mixtures](../../concepts/cards/data-mixtures.md)
- [Mixture Of Experts](../../concepts/cards/mixture-of-experts.md)
- [Pretraining Objectives](../../concepts/cards/pretraining-objectives.md)

## Related chapters

- [04 Training Foundation Models](../../books/04-transformers-and-foundation-models/04-training-foundation-models.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
