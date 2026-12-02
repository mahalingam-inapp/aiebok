# Real-Time Inference

## Capability

Low-latency online model serving behind autoscaling endpoints.

## When to use

Use for interactive assistants and synchronous APIs.

## Provider mapping

| Provider | Typical services |
|---|---|
| AWS | SageMaker real-time endpoints, Bedrock InvokeModel |
| Azure | Azure ML managed online endpoints, Azure OpenAI |
| Google Cloud | Vertex online prediction, Cloud Run + GPU |

## What to test

Measure queue delay, time to first token, and time to completion under steady and burst traffic. Record workload and configured concurrency alongside percentiles.

## Common pitfalls

Cold start, concurrency limits, and tail latency under burst traffic.

## Related study

- [Cloud capability map](../index.md)
- [Enterprise AI building blocks](../../books/12-cloud-and-enterprise-ai-architecture/01-enterprise-ai-building-blocks.md)
- [Identity and trust boundaries](../../books/12-cloud-and-enterprise-ai-architecture/02-identity-data-and-trust-boundaries.md)
