# Compliance & Audit for AI

## Capability

Immutable logs, data retention, and evidence for regulators.

## When to use

Use in regulated industries deploying copilots.

## Provider mapping

| Provider | Typical services |
|---|---|
| AWS | CloudTrail, Config, audit manager |
| Azure | Activity logs, Purview |
| Google Cloud | Audit logs, Assured Workloads |

## What to test

Trace one approved action back to its actor, revision, and policy decision. Show who may read the evidence and how long it is kept.

## Common pitfalls

Audit logs that omit retrieval document IDs.

## Related study

- [Cloud capability map](../index.md)
- [Enterprise AI building blocks](../../books/12-cloud-and-enterprise-ai-architecture/01-enterprise-ai-building-blocks.md)
- [Identity and trust boundaries](../../books/12-cloud-and-enterprise-ai-architecture/02-identity-data-and-trust-boundaries.md)
