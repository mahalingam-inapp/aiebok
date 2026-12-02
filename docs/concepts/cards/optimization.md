# Optimization

## Core explanation

Optimization finds parameters that minimize loss—SGD, Adam, learning-rate schedules, and batch size interact with convergence speed and final quality.

## Example

A too-high learning rate oscillates; too-low wastes GPU hours on a plateau.

## Check your understanding

Log loss per step for three learning rates and pick the fastest stable convergence.

## When to use

Use when behavior must change systematically across many examples and prompts alone cannot reach quality or format targets.

## Limits

Skip when RAG, better prompts, or routing fix the gap with less regression risk.

## Common failure modes

- Overfitting small curated sets
- Catastrophic forgetting of general capabilities
- Train-serve skew from preprocessing differences


## Related concepts

- [Classification](../../concepts/cards/classification.md)
- [Loss Functions](../../concepts/cards/loss-functions.md)
- [Regression](../../concepts/cards/regression.md)
- [Regularization](../../concepts/cards/regularization.md)

## Related chapters

- [02 Supervised Learning](../../books/02-machine-learning-systems/02-supervised-learning.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
