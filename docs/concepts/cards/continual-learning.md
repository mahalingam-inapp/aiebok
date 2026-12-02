# Continual Learning

## Core explanation

Continual learning updates models on new data without catastrophic forgetting of prior tasks. Production systems often prefer explicit versioning and retraining over true continual learning today.

## Example

Adding new product SKUs to classifier without retraining on old SKUs should not collapse accuracy on legacy labels.

## Check your understanding

Measure accuracy on old and new task slices after incremental update versus full retrain baseline.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Long Context](../../concepts/cards/long-context.md)
- [Memory](../../concepts/cards/memory.md)
- [Test Time Adaptation](../../concepts/cards/test-time-adaptation.md)
- [World Models](../../concepts/cards/world-models.md)

## Related chapters

- [05 Long Context World Models And Continual Learning](../../books/13-multimodal-and-frontier-systems/05-long-context-world-models-and-continual-learning.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
