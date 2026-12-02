# Cost Management for AI

## Capability

Budgets, tagging, and unit economics for tokens and GPUs.

## When to use

Use when token spend is tied to product features.

## Provider mapping

| Provider | Typical services |
|---|---|
| AWS | Cost Explorer, budgets, SageMaker savings plans |
| Azure | Cost Management + tags, reservations |
| Google Cloud | Billing budgets, CUDs, label-based chargeback |

## What to test

Calculate total inference, retry, and review cost per verified task. Attribute duplicate charges or a change in workload to the correct service or team.

## Common pitfalls

Untagged environments making per-feature cost invisible.

## Related study

- [Cloud capability map](../index.md)
- [Enterprise AI building blocks](../../books/12-cloud-and-enterprise-ai-architecture/01-enterprise-ai-building-blocks.md)
- [Identity and trust boundaries](../../books/12-cloud-and-enterprise-ai-architecture/02-identity-data-and-trust-boundaries.md)
