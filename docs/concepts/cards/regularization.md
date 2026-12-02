# Regularization

## Core explanation

Regularization penalizes complexity—L2 weight decay, dropout, early stopping—to improve generalization. It trades training fit for deployment stability.

## Example

Dropout on a small tabular network prevents memorizing 500 rows of customer data.

## Check your understanding

Plot train versus validation loss with and without regularization and note the generalization gap.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Classification](../../concepts/cards/classification.md)
- [Loss Functions](../../concepts/cards/loss-functions.md)
- [Optimization](../../concepts/cards/optimization.md)
- [Regression](../../concepts/cards/regression.md)

## Related chapters

- [02 Supervised Learning](../../books/02-machine-learning-systems/02-supervised-learning.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
