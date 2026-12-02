# Private Networking for AI

## Capability

VPC/VNet isolation, private endpoints, and egress control.

## When to use

Use when data residency and exfiltration risk matter.

## Provider mapping

| Provider | Typical services |
|---|---|
| AWS | VPC endpoints for Bedrock/SageMaker, PrivateLink |
| Azure | Private endpoints for Azure OpenAI, VNet integration |
| Google Cloud | VPC-SC, Private Service Connect |

## What to test

Trace the request from runtime to model endpoint and record its route. Test that an unapproved public path fails and the private path still works.

## Common pitfalls

Misconfigured DNS breaking managed service resolution.

## Related study

- [Cloud capability map](../index.md)
- [Enterprise AI building blocks](../../books/12-cloud-and-enterprise-ai-architecture/01-enterprise-ai-building-blocks.md)
- [Identity and trust boundaries](../../books/12-cloud-and-enterprise-ai-architecture/02-identity-data-and-trust-boundaries.md)
