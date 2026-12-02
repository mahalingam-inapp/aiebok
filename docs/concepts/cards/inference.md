# Inference

## Core explanation

Inference applies a trained model to new inputs to produce predictions or generations. Serving latency, cost, and correctness are measured here—not during training.

## Example

A production chatbot runs inference on every user message; batching ten requests changes throughput but not the trained weights.

## Check your understanding

Measure p50 and p95 latency for single and batched requests at fixed concurrency.

## When to use

Use when optimizing latency, cost, or throughput of generation and serving paths.

## Limits

Skip micro-optimizations before measuring end-to-end SLOs and quality slices.

## Common failure modes

- KV cache bugs causing repetition or truncation
- Sampling settings that look fluent but fail eval slices
- Batching that violates latency SLOs


## Related concepts

- [Bias And Variance](../../concepts/cards/bias-and-variance.md)
- [Distribution Shift](../../concepts/cards/distribution-shift.md)
- [Generalization](../../concepts/cards/generalization.md)
- [Training](../../concepts/cards/training.md)

## Related chapters

- [05 Learning And Generalization](../../books/01-foundations-of-intelligence/05-learning-and-generalization.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
