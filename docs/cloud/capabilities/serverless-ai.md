# Serverless AI Glue

## Capability

Event-driven functions for lightweight AI orchestration.

## When to use

Use for webhooks, small transforms, and queue consumers.

## Provider mapping

| Provider | Typical services |
|---|---|
| AWS | Lambda + Bedrock |
| Azure | Azure Functions + Azure OpenAI |
| Google Cloud | Cloud Functions / Cloud Run jobs + Vertex |

## What to test

Replay the same request on a cold invocation and a warm invocation. Track fixed startup time separately and check the function's timeout behavior on a long request.

## Common pitfalls

Timeout limits and cold starts for long LLM calls.

## Related study

- [Cloud capability map](../index.md)
- [Enterprise AI building blocks](../../books/12-cloud-and-enterprise-ai-architecture/01-enterprise-ai-building-blocks.md)
- [Identity and trust boundaries](../../books/12-cloud-and-enterprise-ai-architecture/02-identity-data-and-trust-boundaries.md)
