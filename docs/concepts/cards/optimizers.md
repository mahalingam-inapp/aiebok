# Optimizers

## Core explanation

Optimizers like Adam, AdamW, and SGD with momentum adapt update rules beyond vanilla gradient descent. They affect convergence speed, final loss, and generalization.

## Example

AdamW decouples weight decay from adaptive steps—common default for transformer fine-tuning.

## Check your understanding

Compare final validation metric and training time for Adam versus SGD on the same task.

## When to use

Use when behavior must change systematically across many examples and prompts alone cannot reach quality or format targets.

## Limits

Skip when RAG, better prompts, or routing fix the gap with less regression risk.

## Common failure modes

- Overfitting small curated sets
- Catastrophic forgetting of general capabilities
- Train-serve skew from preprocessing differences


## Related concepts

- [Activations](../../concepts/cards/activations.md)
- [Backpropagation](../../concepts/cards/backpropagation.md)
- [Batch Normalization](../../concepts/cards/batch-normalization.md)
- [Neurons And Layers](../../concepts/cards/neurons-and-layers.md)

## Related chapters

- [04 Neural Networks](../../books/02-machine-learning-systems/04-neural-networks.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
