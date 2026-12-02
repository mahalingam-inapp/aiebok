# Evaluation Specs

## Core explanation

Evaluation specs define datasets, metrics, slices, and release thresholds before shipping. They turn 'good enough' into numbers.

## Example

Eval spec: 200 cases, faithfulness ≥ 0.9, P0 safety cases 100% pass.

## Check your understanding

Block merge if eval spec checklist incomplete in release ticket.

## When to use

Use before every release, model swap, prompt change, or retrieval index migration.

## Limits

Skip aggregate-only metrics when slices or safety cases can hide regressions.

## Common failure modes

- Benchmark overfitting without production-like queries
- Stale eval sets that no longer match user behavior
- LLM judges drifting from human standards


## Related concepts

- [Acceptance Criteria](../../concepts/cards/acceptance-criteria.md)
- [Functional Specifications](../../concepts/cards/functional-specifications.md)
- [Prompt Specs](../../concepts/cards/prompt-specs.md)
- [Tool Contracts](../../concepts/cards/tool-contracts.md)

## Related chapters

- [02 Specification Driven Development](../../books/09-ai-software-and-product-engineering/02-specification-driven-development.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
