# Context Assembly

## Core explanation

Context assembly is the pipeline that gathers instructions, state, evidence, tools, and examples into the final prompt. Order and separation affect model behavior.

## Example

Placing evidence after instructions but before the user question reduces instruction drift in long contexts.

## Check your understanding

Trace one request's assembly stages and verify each section matches the spec template.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Compression](../../concepts/cards/compression.md)
- [Context Windows](../../concepts/cards/context-windows.md)
- [Ranking](../../concepts/cards/ranking.md)
- [Token Budgeting](../../concepts/cards/token-budgeting.md)

## Related chapters

- [03 Context Construction](../../books/05-prompt-and-context-engineering/03-context-construction.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
