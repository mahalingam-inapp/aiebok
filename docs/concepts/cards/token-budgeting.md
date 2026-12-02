# Token Budgeting

## Core explanation

Token budgeting allocates fixed slices of the context window to system, history, evidence, and completion. Explicit budgets prevent silent truncation of critical sections.

## Example

Reserving 500 tokens for output ensures answers are not cut mid-sentence when evidence fills the window.

## Check your understanding

Log per-section token usage and alert when system prompt exceeds 10% of window.

## When to use

Use when optimizing latency, cost, or throughput of generation and serving paths.

## Limits

Skip micro-optimizations before measuring end-to-end SLOs and quality slices.

## Common failure modes

- KV cache bugs causing repetition or truncation
- Sampling settings that look fluent but fail eval slices
- Batching that violates latency SLOs


## Related concepts

- [Compression](../../concepts/cards/compression.md)
- [Context Assembly](../../concepts/cards/context-assembly.md)
- [Context Windows](../../concepts/cards/context-windows.md)
- [Ranking](../../concepts/cards/ranking.md)

## Related chapters

- [03 Context Construction](../../books/05-prompt-and-context-engineering/03-context-construction.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
