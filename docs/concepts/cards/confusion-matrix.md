# Confusion Matrix

## Core explanation

A confusion matrix counts predicted versus actual classes, exposing which errors dominate. It is essential when classes are imbalanced or costs asymmetric.

## Example

A router may confuse 'billing' with 'refund' while rarely missing 'outage'—the matrix shows where to invest labeling.

## Check your understanding

Compute per-class precision and recall from the matrix on a stratified test set.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Calibration](../../concepts/cards/calibration.md)
- [Cross Validation](../../concepts/cards/cross-validation.md)
- [Precision And Recall](../../concepts/cards/precision-and-recall.md)
- [Slice Analysis](../../concepts/cards/slice-analysis.md)

## Related chapters

- [05 Evaluation And Error Analysis](../../books/02-machine-learning-systems/05-evaluation-and-error-analysis.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
