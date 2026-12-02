# Data Leakage

## Core explanation

Data leakage lets information from the target or future timesteps into features or labels during training. It inflates offline metrics while production performance collapses.

## Example

Including the support agent's resolution note written after closure as a feature perfectly predicts reopen—uselessly.

## Check your understanding

Run a feature audit: remove each suspicious column and watch for unrealistic AUC drops that signal leakage.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Baselines](../../concepts/cards/baselines.md)
- [Features And Labels](../../concepts/cards/features-and-labels.md)
- [Problem Framing](../../concepts/cards/problem-framing.md)
- [Sampling](../../concepts/cards/sampling.md)

## Related chapters

- [01 Problems Data And Baselines](../../books/02-machine-learning-systems/01-problems-data-and-baselines.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
