# Versioning

## Core explanation

Versioning tracks prompts, models, indexes, and eval suites so changes are attributable and reversible.

## Example

Prod trace includes prompt v3.1, model llama-3-8b-q4, index 2024-06-01.

## Check your understanding

Rollback drill: revert one version dimension and restore prior metric within one hour.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Canaries](../../concepts/cards/canaries.md)
- [Continuous Evaluation](../../concepts/cards/continuous-evaluation.md)
- [Finops](../../concepts/cards/finops.md)
- [Tracing](../../concepts/cards/tracing.md)

## Related chapters

- [06 Llmops](../../books/11-training-serving-and-ai-operations/06-llmops.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
