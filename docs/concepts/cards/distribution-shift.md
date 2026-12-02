# Distribution Shift

## Core explanation

Distribution shift occurs when deployment data differs from training data in language, demographics, seasonality, or product mix. Models degrade silently when shift is unmonitored.

## Example

A model trained pre-acquisition fails on the acquired company's ticket vocabulary until retrained or augmented.

## Check your understanding

Monitor slice metrics weekly and alert when any slice drops more than five points from its baseline.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Bias And Variance](../../concepts/cards/bias-and-variance.md)
- [Generalization](../../concepts/cards/generalization.md)
- [Inference](../../concepts/cards/inference.md)
- [Training](../../concepts/cards/training.md)

## Related chapters

- [05 Learning And Generalization](../../books/01-foundations-of-intelligence/05-learning-and-generalization.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
