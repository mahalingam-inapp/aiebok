# Slice Analysis

## Core explanation

Slice analysis evaluates metrics on subpopulations—language, product, tenant—to catch aggregate illusions. A model can pass overall while failing high-value segments.

## Example

95% accuracy overall can hide 60% on enterprise accounts or non-English queries.

## Check your understanding

Define three production-representative slices and require each meets its release threshold.

## When to use

Use before every release, model swap, prompt change, or retrieval index migration.

## Limits

Skip aggregate-only metrics when slices or safety cases can hide regressions.

## Common failure modes

- Benchmark overfitting without production-like queries
- Stale eval sets that no longer match user behavior
- LLM judges drifting from human standards


## Related concepts

- [Calibration](../../concepts/cards/calibration.md)
- [Confusion Matrix](../../concepts/cards/confusion-matrix.md)
- [Cross Validation](../../concepts/cards/cross-validation.md)
- [Precision And Recall](../../concepts/cards/precision-and-recall.md)

## Related chapters

- [05 Evaluation And Error Analysis](../../books/02-machine-learning-systems/05-evaluation-and-error-analysis.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
