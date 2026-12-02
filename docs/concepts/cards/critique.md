# Critique

## Core explanation

Critique models or rubrics evaluate drafts and suggest fixes before finalization. Separating generation from critique reduces shared blind spots.

## Example

A critic flags unsupported claims in a research draft before user delivery.

## Check your understanding

Measure error reduction with generate-then-critique versus single-pass on 50 tasks.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Best Of N](../../concepts/cards/best-of-n.md)
- [Self Consistency](../../concepts/cards/self-consistency.md)
- [Tests](../../concepts/cards/tests.md)
- [Verifiers](../../concepts/cards/verifiers.md)

## Related chapters

- [03 Verification And Critique](../../books/07-reasoning-and-tool-use/03-verification-and-critique.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
