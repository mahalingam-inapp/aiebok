# Task Definitions

## Core explanation

Task definitions specify input, expected output, constraints, and graders for eval cases. Vague tasks produce noisy, incomparable metrics.

## Example

'Summarize ticket' becomes 'Extract product, issue, sentiment JSON matching schema X'.

## Check your understanding

Peer-review ten task definitions for ambiguity before adding to gold set.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Gold Datasets](../../concepts/cards/gold-datasets.md)
- [Rubrics](../../concepts/cards/rubrics.md)
- [Slices](../../concepts/cards/slices.md)
- [Thresholds](../../concepts/cards/thresholds.md)

## Related chapters

- [01 Evaluation As Requirements](../../books/10-evaluation-safety-and-governance/01-evaluation-as-requirements.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
