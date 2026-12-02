# Abstention

## Core explanation

Abstention lets a system refuse or defer when confidence is insufficient, routing cases to humans or safer paths. It prevents forced wrong answers on ambiguous inputs.

## Example

A benefits bot abstains on incomplete forms instead of guessing eligibility that triggers appeals.

## Check your understanding

Measure coverage (non-abstain rate) versus accuracy on handled cases and set abstention to hit a risk target.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Answer Validation](../../concepts/cards/answer-validation.md)
- [Calibration](../../concepts/cards/calibration.md)
- [Citation Precision](../../concepts/cards/citation-precision.md)
- [Decision Thresholds](../../concepts/cards/decision-thresholds.md)

## Related chapters

- [06 Engineering With Uncertainty](../../books/01-foundations-of-intelligence/06-engineering-with-uncertainty.md)
- [05 Rag Generation And Citations](../../books/06-knowledge-and-retrieval-systems/05-rag-generation-and-citations.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
