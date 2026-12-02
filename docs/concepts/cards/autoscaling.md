# Autoscaling

## Core explanation

Autoscaling adjusts inference replica count based on CPU, GPU utilization, or queue depth.

## Example

Scale GPU pods from 2 to 10 when p95 queue wait exceeds 500ms.

## Check your understanding

Load spike test verifies scale-up within target minutes without error burst.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Containers](../../concepts/cards/containers.md)
- [Fallbacks](../../concepts/cards/fallbacks.md)
- [Model Routing](../../concepts/cards/model-routing.md)
- [Resilience](../../concepts/cards/resilience.md)

## Related chapters

- [05 Deployment And Routing](../../books/11-training-serving-and-ai-operations/05-deployment-and-routing.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
