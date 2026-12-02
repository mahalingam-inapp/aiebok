# Structured Output

## Core explanation

Structured output forces models to emit machine-parseable formats—JSON, XML, tool calls—via prompting or constrained decoding. Parsers must still validate because models can violate schema.

## Example

An invoice extractor returns JSON fields consumed directly by ERP ingestion.

## Check your understanding

Measure schema pass rate on 200 adversarial and normal inputs post-generation.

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
- [Retries](../../concepts/cards/retries.md)
- [Validation](../../concepts/cards/validation.md)

## Related chapters

- [02 Structured Generation](../../books/05-prompt-and-context-engineering/02-structured-generation.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
