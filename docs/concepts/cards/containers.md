# Containers

## Core explanation

Containers package model servers with dependencies for reproducible deployment across environments.

## Example

Docker image pins CUDA, Python, and model weights hash for prod inference.

## Check your understanding

Scan container image for CVEs; block deploy on critical unfixed vulnerabilities.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Autoscaling](../../concepts/cards/autoscaling.md)
- [Fallbacks](../../concepts/cards/fallbacks.md)
- [Model Routing](../../concepts/cards/model-routing.md)
- [Resilience](../../concepts/cards/resilience.md)

## Related chapters

- [05 Deployment And Routing](../../books/11-training-serving-and-ai-operations/05-deployment-and-routing.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
