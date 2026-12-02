# Context Traces

## Core explanation

Context traces log the assembled prompt sections, token counts, and sources for debugging and compliance. They make probabilistic failures reproducible.

## Example

Replaying a failed answer with its trace shows whether retrieval or ranking dropped the key passage.

## Check your understanding

Sample 1% of requests with full traces retained for 30 days minimum.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [A B Tests](../../concepts/cards/a-b-tests.md)
- [Caching](../../concepts/cards/caching.md)
- [Prompt Versioning](../../concepts/cards/prompt-versioning.md)
- [Regression Evaluation](../../concepts/cards/regression-evaluation.md)

## Related chapters

- [06 Prompt And Context Operations](../../books/05-prompt-and-context-engineering/06-prompt-and-context-operations.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
