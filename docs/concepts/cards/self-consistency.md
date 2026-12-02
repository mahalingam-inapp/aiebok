# Self Consistency

## Core explanation

Self-consistency samples multiple reasoning paths and aggregates answers by majority vote. It improves reliability when individual samples are noisy.

## Example

Five chain-of-thought samples that agree on '42' outweigh one outlier '41'.

## Check your understanding

Compare accuracy of majority vote versus single sample at equal total token budget.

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
- [Critique](../../concepts/cards/critique.md)
- [Tests](../../concepts/cards/tests.md)
- [Verifiers](../../concepts/cards/verifiers.md)

## Related chapters

- [03 Verification And Critique](../../books/07-reasoning-and-tool-use/03-verification-and-critique.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
