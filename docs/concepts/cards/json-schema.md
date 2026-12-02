# Json Schema

## Core explanation

JSON Schema declares required fields, types, and constraints that validators enforce after model generation. It turns free-form text into typed data boundaries.

## Example

Rejecting payloads where 'total' is a string prevents silent accounting errors from plausible JSON.

## Check your understanding

Validate three intentionally invalid payloads and confirm distinct error reasons.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Repair](../../concepts/cards/repair.md)
- [Retries](../../concepts/cards/retries.md)
- [Structured Output](../../concepts/cards/structured-output.md)
- [Validation](../../concepts/cards/validation.md)

## Related chapters

- [02 Structured Generation](../../books/05-prompt-and-context-engineering/02-structured-generation.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
