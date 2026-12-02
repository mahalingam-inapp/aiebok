# Ranking

## Core explanation

Ranking orders candidates—retrieved passages or context sections—by relevance, recency, or priority before the model sees them. Final order determines what fits in the token budget and what the model can cite.

## Example

Reranking retrieved chunks by cross-encoder score beats vector order alone for policy QA.

## Check your understanding

Compare nDCG@5 or answer faithfulness before and after reranking at equal token budget.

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
- [Context Assembly](../../concepts/cards/context-assembly.md)
- [Context Windows](../../concepts/cards/context-windows.md)
- [Token Budgeting](../../concepts/cards/token-budgeting.md)

## Related chapters

- [03 Context Construction](../../books/05-prompt-and-context-engineering/03-context-construction.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
