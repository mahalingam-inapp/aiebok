# Precision And Recall

## Core explanation

Precision is correctness among positive predictions; recall is coverage of actual positives. Trading them off reflects whether false positives or false negatives hurt more.

## Example

High recall in safety alerts catches more incidents; high precision in auto-replies avoids annoying customers.

## Check your understanding

Plot precision-recall curve and mark the operating point that meets your cost constraint.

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
- [Slice Analysis](../../concepts/cards/slice-analysis.md)

## Related chapters

- [05 Evaluation And Error Analysis](../../books/02-machine-learning-systems/05-evaluation-and-error-analysis.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
