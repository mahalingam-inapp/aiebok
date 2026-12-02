# Continuous Evaluation

## Core explanation

Continuous evaluation runs production or shadow traffic against eval suites to detect drift post-release.

## Example

Nightly job scores 500 sampled prod queries with LLM judge against rubric.

## Check your understanding

Alert when rolling 7-day faithfulness drops below threshold versus launch baseline.

## When to use

Use before every release, model swap, prompt change, or retrieval index migration.

## Limits

Skip aggregate-only metrics when slices or safety cases can hide regressions.

## Common failure modes

- Benchmark overfitting without production-like queries
- Stale eval sets that no longer match user behavior
- LLM judges drifting from human standards


## Related concepts

- [Canaries](../../concepts/cards/canaries.md)
- [Finops](../../concepts/cards/finops.md)
- [Tracing](../../concepts/cards/tracing.md)
- [Versioning](../../concepts/cards/versioning.md)

## Related chapters

- [06 Llmops](../../books/11-training-serving-and-ai-operations/06-llmops.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
