# Regression Evaluation

## Core explanation

Regression evaluation re-runs fixed test suites after prompt or context changes to catch quality drops. It complements aggregate monitoring with known hard cases.

## Example

A 30-case eval set includes injection attempts and acronym queries that must never regress.

## Check your understanding

Block release if any P0 case fails or overall score drops more than two points.

## When to use

Use before every release, model swap, prompt change, or retrieval index migration.

## Limits

Skip aggregate-only metrics when slices or safety cases can hide regressions.

## Common failure modes

- Benchmark overfitting without production-like queries
- Stale eval sets that no longer match user behavior
- LLM judges drifting from human standards


## Related concepts

- [A B Tests](../../concepts/cards/a-b-tests.md)
- [Caching](../../concepts/cards/caching.md)
- [Context Traces](../../concepts/cards/context-traces.md)
- [Prompt Versioning](../../concepts/cards/prompt-versioning.md)

## Related chapters

- [06 Prompt And Context Operations](../../books/05-prompt-and-context-engineering/06-prompt-and-context-operations.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
