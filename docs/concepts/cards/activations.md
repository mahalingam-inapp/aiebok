# Activations

## Core explanation

Activation functions introduce nonlinearity—ReLU, GELU, sigmoid—without which deep networks collapse to linear maps. Choice affects gradient flow and training stability.

## Example

GELU in transformers smooths gradients compared to ReLU for language modeling at scale.

## Check your understanding

Compare training convergence with ReLU versus GELU on the same architecture and seed.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Backpropagation](../../concepts/cards/backpropagation.md)
- [Batch Normalization](../../concepts/cards/batch-normalization.md)
- [Neurons And Layers](../../concepts/cards/neurons-and-layers.md)
- [Optimizers](../../concepts/cards/optimizers.md)

## Related chapters

- [04 Neural Networks](../../books/02-machine-learning-systems/04-neural-networks.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
