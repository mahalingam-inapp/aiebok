# Decision Thresholds

## Core explanation

Decision thresholds turn continuous scores into actions—approve, escalate, or abstain. They encode business costs and should be tuned on validation data, not defaults.

## Example

Raising a fraud threshold reduces false positives but increases missed fraud; the optimum depends on chargeback cost.

## Check your understanding

Sweep thresholds on a validation set and plot precision-recall against expected dollar cost.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Abstention](../../concepts/cards/abstention.md)
- [Calibration](../../concepts/cards/calibration.md)
- [Expected Cost](../../concepts/cards/expected-cost.md)
- [Human Review](../../concepts/cards/human-review.md)

## Related chapters

- [06 Engineering With Uncertainty](../../books/01-foundations-of-intelligence/06-engineering-with-uncertainty.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
