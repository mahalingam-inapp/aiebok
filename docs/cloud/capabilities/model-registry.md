# Model Registry & Artifacts

## Capability

Versioned model packages, metrics, and promotion workflow.

## When to use

Use when multiple teams deploy models and rollback must be auditable.

## Provider mapping

| Provider | Typical services |
|---|---|
| AWS | SageMaker Model Registry, ECR |
| Azure | Azure ML registry, ACR |
| Google Cloud | Vertex Model Registry, Artifact Registry |

## What to test

Try to promote an artifact without its approval record. Verify the gate holds, then restore a known revision and record the data, configuration, and evaluation identifiers.

## Common pitfalls

Registry drift if local experiments never get registered.

## Related study

- [Cloud capability map](../index.md)
- [Enterprise AI building blocks](../../books/12-cloud-and-enterprise-ai-architecture/01-enterprise-ai-building-blocks.md)
- [Identity and trust boundaries](../../books/12-cloud-and-enterprise-ai-architecture/02-identity-data-and-trust-boundaries.md)
