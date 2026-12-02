# Observability for LLM Systems

## Capability

Traces, metrics, and logs for prompts, retrieval, tools, and outputs.

## When to use

Use from day one—debugging RAG without traces is guesswork.

## Provider mapping

| Provider | Typical services |
|---|---|
| AWS | CloudWatch, X-Ray, OpenTelemetry on Lambda/ECS |
| Azure | Azure Monitor, Application Insights |
| Google Cloud | Cloud Logging, Cloud Trace, custom metrics |

## What to test

Trace one accepted and one denied request from ingress to response. Confirm the stages link correctly and raw restricted input is absent from exported fields.

## Common pitfalls

Logging raw prompts with PII into immutable log stores.

## Related study

- [Cloud capability map](../index.md)
- [Enterprise AI building blocks](../../books/12-cloud-and-enterprise-ai-architecture/01-enterprise-ai-building-blocks.md)
- [Identity and trust boundaries](../../books/12-cloud-and-enterprise-ai-architecture/02-identity-data-and-trust-boundaries.md)
