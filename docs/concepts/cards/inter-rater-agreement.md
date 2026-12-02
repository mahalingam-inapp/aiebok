# Inter Rater Agreement

## Core explanation

Inter-rater agreement measures how consistently multiple human graders apply rubrics—Cohen's kappa, Krippendorff's alpha.

## Example

Low agreement on tone dimension means rubric needs refinement before scaling labeling.

## Check your understanding

Compute kappa per rubric dimension; block scaling if below 0.6.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Confidence Intervals](../../concepts/cards/confidence-intervals.md)
- [Deterministic Metrics](../../concepts/cards/deterministic-metrics.md)
- [Human Evaluation](../../concepts/cards/human-evaluation.md)
- [Llm Judges](../../concepts/cards/llm-judges.md)

## Related chapters

- [02 Metrics And Human Judgment](../../books/10-evaluation-safety-and-governance/02-metrics-and-human-judgment.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
