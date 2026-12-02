# Classification

## Core explanation

Classification assigns inputs to discrete categories via scores converted to labels. Thresholds, class imbalance, and cost asymmetry matter as much as raw accuracy.

## Example

Binary fraud classification at 0.5 default threshold wastes money when false positives cost $2 and false negatives cost $200.

## Check your understanding

Publish confusion matrix and per-class recall on a stratified validation set.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Loss Functions](../../concepts/cards/loss-functions.md)
- [Optimization](../../concepts/cards/optimization.md)
- [Regression](../../concepts/cards/regression.md)
- [Regularization](../../concepts/cards/regularization.md)

## Related chapters

- [02 Supervised Learning](../../books/02-machine-learning-systems/02-supervised-learning.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
