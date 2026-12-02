# ML & LLM Pipelines

## Capability

Orchestrated train/eval/deploy workflows with reproducible steps.

## When to use

Use when eval-gated promotion requires repeatable automation.

## Provider mapping

| Provider | Typical services |
|---|---|
| AWS | SageMaker Pipelines, Step Functions |
| Azure | Azure ML pipelines, MLflow |
| Google Cloud | Vertex Pipelines, Kubeflow on GKE |

## What to test

Interrupt the pipeline after validation. Resume using the same dataset and job IDs and verify the final artifact references that validated run exactly once.

## Common pitfalls

Pipeline fragility if secrets, data paths, and versions are implicit.

## Related study

- [Cloud capability map](../index.md)
- [Enterprise AI building blocks](../../books/12-cloud-and-enterprise-ai-architecture/01-enterprise-ai-building-blocks.md)
- [Identity and trust boundaries](../../books/12-cloud-and-enterprise-ai-architecture/02-identity-data-and-trust-boundaries.md)
