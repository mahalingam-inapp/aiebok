# Latency

## Core explanation

Latency is time from request to usable response—dominated by model, retrieval, tools, and serialization. User workflows break when p95 exceeds interaction tolerance.

## Example

Adding reranking adds 200ms; measure whether task success gain justifies it.

## Check your understanding

Track p50 and p95 end-to-end latency with breakdown by stage in traces.

## When to use

Use when optimizing latency, cost, or throughput of generation and serving paths.

## Limits

Skip micro-optimizations before measuring end-to-end SLOs and quality slices.

## Common failure modes

- KV cache bugs causing repetition or truncation
- Sampling settings that look fluent but fail eval slices
- Batching that violates latency SLOs


## Related concepts

- [Budgets](../../concepts/cards/budgets.md)
- [Cost Quality Curves](../../concepts/cards/cost-quality-curves.md)
- [Routing](../../concepts/cards/routing.md)
- [Test Time Compute](../../concepts/cards/test-time-compute.md)

## Related chapters

- [06 Reasoning System Economics](../../books/07-reasoning-and-tool-use/06-reasoning-system-economics.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
