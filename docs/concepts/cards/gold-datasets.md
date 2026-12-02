# Gold Datasets

## Core explanation

Gold datasets hold authoritative labels or reference outputs for evaluation. They require versioning, access control, and refresh cadence.

## Example

200 lawyer-reviewed contract clauses with gold entity spans versioned quarterly.

## Check your understanding

Hash dataset version in every eval report; reject runs on unversioned snapshots.

## When to use

Use when behavior must change systematically across many examples and prompts alone cannot reach quality or format targets.

## Limits

Skip when RAG, better prompts, or routing fix the gap with less regression risk.

## Common failure modes

- Overfitting small curated sets
- Catastrophic forgetting of general capabilities
- Train-serve skew from preprocessing differences


## Related concepts

- [Rubrics](../../concepts/cards/rubrics.md)
- [Slices](../../concepts/cards/slices.md)
- [Task Definitions](../../concepts/cards/task-definitions.md)
- [Thresholds](../../concepts/cards/thresholds.md)

## Related chapters

- [01 Evaluation As Requirements](../../books/10-evaluation-safety-and-governance/01-evaluation-as-requirements.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
