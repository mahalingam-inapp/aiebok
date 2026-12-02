# Workflow Orchestration

## Capability

Long-running AI workflows with retries and human steps.

## When to use

Use for multi-step ingestion, eval, and approval flows.

## Provider mapping

| Provider | Typical services |
|---|---|
| AWS | Step Functions, MWAA |
| Azure | Logic Apps, Durable Functions |
| Google Cloud | Cloud Workflows, Composer |

## What to test

Pause at approval, restart the worker, and replay the same event. Confirm the applied effect appears once and a denied case has no effect.

## Common pitfalls

State machine sprawl without idempotent task design.

## Related study

- [Cloud capability map](../index.md)
- [Enterprise AI building blocks](../../books/12-cloud-and-enterprise-ai-architecture/01-enterprise-ai-building-blocks.md)
- [Identity and trust boundaries](../../books/12-cloud-and-enterprise-ai-architecture/02-identity-data-and-trust-boundaries.md)
