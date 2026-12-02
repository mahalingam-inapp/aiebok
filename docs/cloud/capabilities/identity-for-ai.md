# Identity for AI Workloads

## Capability

Authentication and authorization for humans, services, and agents.

## When to use

Use before any production model or retrieval endpoint.

## Provider mapping

| Provider | Typical services |
|---|---|
| AWS | IAM roles, Identity Center, resource policies |
| Azure | Microsoft Entra ID, managed identities |
| Google Cloud | Cloud IAM, workload identity |

## What to test

Use two signed-in users with different scopes. Confirm that the same valid query can access only the policy allowed to each identity.

## Common pitfalls

Over-broad API keys shared across environments.

## Related study

- [Cloud capability map](../index.md)
- [Enterprise AI building blocks](../../books/12-cloud-and-enterprise-ai-architecture/01-enterprise-ai-building-blocks.md)
- [Identity and trust boundaries](../../books/12-cloud-and-enterprise-ai-architecture/02-identity-data-and-trust-boundaries.md)
