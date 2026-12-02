# Disaster Recovery for AI Services

## Capability

Backups, multi-region failover, and RPO/RTO for indexes and models.

## When to use

Use when assistants are business-critical.

## Provider mapping

| Provider | Typical services |
|---|---|
| AWS | Cross-region S3 replication, multi-AZ endpoints |
| Azure | Geo-redundant storage, paired regions |
| Google Cloud | Multi-region GCS, dual-region buckets |

## What to test

Restore a versioned model route, index, and policy from known artifacts. Replay both a normal and a restricted request, and record observed recovery time.

## Common pitfalls

Vector indexes rebuilt slowly without reindex runbooks.

## Related study

- [Cloud capability map](../index.md)
- [Enterprise AI building blocks](../../books/12-cloud-and-enterprise-ai-architecture/01-enterprise-ai-building-blocks.md)
- [Identity and trust boundaries](../../books/12-cloud-and-enterprise-ai-architecture/02-identity-data-and-trust-boundaries.md)
