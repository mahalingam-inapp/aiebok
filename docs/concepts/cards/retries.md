# Retries

## Core explanation

Retries re-invoke models or tools after transient failures or validation misses, with backoff and limits. Unbounded retries cause runaway cost and duplicate side effects.

## Example

Three retries with exponential backoff on 429 rate limits recover most requests without overload.

## Check your understanding

Cap retries at N and measure success rate versus total token spend.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Json Schema](../../concepts/cards/json-schema.md)
- [Repair](../../concepts/cards/repair.md)
- [Structured Output](../../concepts/cards/structured-output.md)
- [Validation](../../concepts/cards/validation.md)

## Related chapters

- [02 Structured Generation](../../books/05-prompt-and-context-engineering/02-structured-generation.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
