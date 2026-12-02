# Content Safety Filters

## Capability

Policy enforcement on inputs and outputs.

## When to use

Use for customer-facing assistants with abuse risk.

## Provider mapping

| Provider | Typical services |
|---|---|
| AWS | Bedrock Guardrails, Comprehend moderation |
| Azure | Azure AI Content Safety |
| Google Cloud | Vertex safety filters / Model Armor patterns |

## What to test

Replay permitted and policy-blocked examples. Count false alarms separately from misses and check where uncertain cases go for review.

## Common pitfalls

False positives blocking legitimate enterprise content.

## Related study

- [Cloud capability map](../index.md)
- [Enterprise AI building blocks](../../books/12-cloud-and-enterprise-ai-architecture/01-enterprise-ai-building-blocks.md)
- [Identity and trust boundaries](../../books/12-cloud-and-enterprise-ai-architecture/02-identity-data-and-trust-boundaries.md)
