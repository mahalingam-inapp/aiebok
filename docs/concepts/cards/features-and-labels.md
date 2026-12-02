# Features And Labels

## Core explanation

Features are inputs available when a prediction is made. Labels are outcomes used for training and evaluation and can arrive later. A feature computed using a later outcome can make offline scores look better than real predictions.

## Example

Using 'time to resolution' as a feature to predict escalation leaks the outcome into the input.

## Check your understanding

For each feature, document availability timestamp relative to prediction time and reject any post-outcome fields.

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
- [Data Leakage](../../concepts/cards/data-leakage.md)
- [Problem Framing](../../concepts/cards/problem-framing.md)
- [Sampling](../../concepts/cards/sampling.md)

## Related chapters

- [01 Problems Data And Baselines](../../books/02-machine-learning-systems/01-problems-data-and-baselines.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
