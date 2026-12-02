# Deterministic Metrics

## Core explanation

Deterministic metrics—exact match, F1 on spans, JSON validity—give reproducible scores without sampling variance.

## Example

Schema validation pass rate is deterministic; helpfulness often is not.

## Check your understanding

Prefer deterministic metrics for CI gates; use statistical metrics with confidence intervals for quality tracking.

## When to use

Use before every release, model swap, prompt change, or retrieval index migration.

## Limits

Skip aggregate-only metrics when slices or safety cases can hide regressions.

## Common failure modes

- Benchmark overfitting without production-like queries
- Stale eval sets that no longer match user behavior
- LLM judges drifting from human standards


## Related concepts

- [Confidence Intervals](../../concepts/cards/confidence-intervals.md)
- [Human Evaluation](../../concepts/cards/human-evaluation.md)
- [Inter Rater Agreement](../../concepts/cards/inter-rater-agreement.md)
- [Llm Judges](../../concepts/cards/llm-judges.md)

## Related chapters

- [02 Metrics And Human Judgment](../../books/10-evaluation-safety-and-governance/02-metrics-and-human-judgment.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
