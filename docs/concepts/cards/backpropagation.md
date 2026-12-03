# Backpropagation

## Core explanation

Backpropagation applies the chain rule to compute gradients through layered computations efficiently. It enables training deep networks but requires careful initialization and normalization.

## Example

One backward pass from loss to weights updates every layer in a classifier simultaneously.

## Check your understanding

Verify gradients with finite differences on a tiny network for one batch.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Activations](../../concepts/cards/activations.md)
- [Batch Normalization](../../concepts/cards/batch-normalization.md)
- [Neurons And Layers](../../concepts/cards/neurons-and-layers.md)
- [Optimizers](../../concepts/cards/optimizers.md)

## Related chapters

- [04 Neural Networks](../../books/02-machine-learning-systems/04-neural-networks.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
