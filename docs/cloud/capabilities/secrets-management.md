# Secrets & Key Management

## Capability

Store API keys, DB credentials, and encryption keys safely.

## When to use

Use for every external model provider credential.

## Provider mapping

| Provider | Typical services |
|---|---|
| AWS | Secrets Manager, KMS |
| Azure | Key Vault |
| Google Cloud | Secret Manager, Cloud KMS |

## What to test

Rotate a credentials fixture and verify the workload uses the new version. Check that the old credential is rejected and neither appears in logs.

## Common pitfalls

Secrets in environment variables logged by crash dumps.

## Related study

- [Cloud capability map](../index.md)
- [Enterprise AI building blocks](../../books/12-cloud-and-enterprise-ai-architecture/01-enterprise-ai-building-blocks.md)
- [Identity and trust boundaries](../../books/12-cloud-and-enterprise-ai-architecture/02-identity-data-and-trust-boundaries.md)
