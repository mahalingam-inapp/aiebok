# Model Registry

## Core explanation

A model registry stores versioned models with stage labels—staging, production, archived—and metadata for audit. It is the handoff point between ML and serving teams.

## Example

Promoting v3.2 to production requires passing eval gates linked in the registry entry.

## Check your understanding

Trace one production prediction back to registry version, training data hash, and eval report.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Data Validation](../../concepts/cards/data-validation.md)
- [Drift](../../concepts/cards/drift.md)
- [Experiment Tracking](../../concepts/cards/experiment-tracking.md)
- [Monitoring](../../concepts/cards/monitoring.md)

## Related chapters

- [06 The Ml Lifecycle](../../books/02-machine-learning-systems/06-the-ml-lifecycle.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
