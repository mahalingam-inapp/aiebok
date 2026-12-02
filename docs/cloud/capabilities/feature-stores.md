# Feature Stores

## Capability

Consistent offline/online features for ML and ranking systems.

## When to use

Use when training-serving skew breaks ranking or fraud models.

## Provider mapping

| Provider | Typical services |
|---|---|
| AWS | SageMaker Feature Store |
| Azure | Azure ML feature store patterns |
| Google Cloud | Vertex Feature Store |

## What to test

Construct an example with a value that arrived after prediction time. Ensure the training join excludes it and compare online and offline results for one raw record.

## Common pitfalls

Operational overhead unless feature reuse is organization-wide.

## Related study

- [Cloud capability map](../index.md)
- [Enterprise AI building blocks](../../books/12-cloud-and-enterprise-ai-architecture/01-enterprise-ai-building-blocks.md)
- [Identity and trust boundaries](../../books/12-cloud-and-enterprise-ai-architecture/02-identity-data-and-trust-boundaries.md)
