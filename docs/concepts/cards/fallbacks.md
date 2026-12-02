# Fallbacks

## Core explanation

Fallbacks switch to alternate models, cached answers, or human handoff when primary path fails.

## Example

If primary API 503, serve smaller local model with degraded-quality banner.

## Check your understanding

Chaos-test primary failure; verify fallback activates within SLA with metric logged.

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
- [Containers](../../concepts/cards/containers.md)
- [Model Routing](../../concepts/cards/model-routing.md)
- [Resilience](../../concepts/cards/resilience.md)

## Related chapters

- [05 Deployment And Routing](../../books/11-training-serving-and-ai-operations/05-deployment-and-routing.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
