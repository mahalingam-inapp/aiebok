# Neurons And Layers

## Core explanation

Neurons apply activations to weighted sums; layers stack these transforms into composable functions. Depth lets networks build hierarchical abstractions.

## Example

First layers in vision nets detect edges; deeper layers combine them into parts and objects.

## Check your understanding

Inspect activation histograms per layer during training to catch dying ReLU or saturation.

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
- [Backpropagation](../../concepts/cards/backpropagation.md)
- [Batch Normalization](../../concepts/cards/batch-normalization.md)
- [Optimizers](../../concepts/cards/optimizers.md)

## Related chapters

- [04 Neural Networks](../../books/02-machine-learning-systems/04-neural-networks.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
