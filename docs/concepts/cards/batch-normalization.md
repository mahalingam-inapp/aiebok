# Batch Normalization

## Core explanation

Batch normalization standardizes each feature channel using statistics estimated from the training batch, then applies learned scale and offset. At inference, the usual implementation uses stored running statistics.

## Example

In a layer with two channels, compute a separate mean and variance for each channel across the training examples. The two channels need not have similar distributions.

## Check your understanding

Hold the input fixed and check that inference does not depend on which other examples are in its batch.

## When to use

Use when optimizing latency, cost, or throughput of generation and serving paths.

## Limits

Skip micro-optimizations before measuring end-to-end SLOs and quality slices.

## Common failure modes

- KV cache bugs causing repetition or truncation
- Sampling settings that look fluent but fail eval slices
- Batching that violates latency SLOs


## Related concepts

- [Activations](../../concepts/cards/activations.md)
- [Backpropagation](../../concepts/cards/backpropagation.md)
- [Neurons And Layers](../../concepts/cards/neurons-and-layers.md)
- [Optimizers](../../concepts/cards/optimizers.md)

## Related chapters

- [04 Neural Networks](../../books/02-machine-learning-systems/04-neural-networks.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
