# API Gateways for AI Services

## Capability

Rate limits, auth, routing, and request logging at the edge.

## When to use

Use when many clients hit shared model/retrieval backends.

## Provider mapping

| Provider | Typical services |
|---|---|
| AWS | API Gateway, ALB |
| Azure | API Management, Application Gateway |
| Google Cloud | Apigee, Cloud Endpoints |

## What to test

Send the same request with valid, expired, and insufficient credentials. Confirm each outcome and test how overload is reported to the caller.

## Common pitfalls

Gateway becomes a bottleneck without caching and routing rules.

## Related study

- [Cloud capability map](../index.md)
- [Enterprise AI building blocks](../../books/12-cloud-and-enterprise-ai-architecture/01-enterprise-ai-building-blocks.md)
- [Identity and trust boundaries](../../books/12-cloud-and-enterprise-ai-architecture/02-identity-data-and-trust-boundaries.md)
