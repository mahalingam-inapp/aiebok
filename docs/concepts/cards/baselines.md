# Baselines

## Core explanation

Baselines are simple reference methods—majority class, linear model, keyword rules—that quantify what complexity must beat. Without them, teams cannot justify neural networks or LLMs.

## Example

A TF–IDF logistic regression baseline on ticket routing sets the bar before trying embeddings.

## Check your understanding

Report baseline and candidate metrics on identical splits; require statistically meaningful uplift for release.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Data Leakage](../../concepts/cards/data-leakage.md)
- [Features And Labels](../../concepts/cards/features-and-labels.md)
- [Problem Framing](../../concepts/cards/problem-framing.md)
- [Sampling](../../concepts/cards/sampling.md)

## Related chapters

- [01 Problems Data And Baselines](../../books/02-machine-learning-systems/01-problems-data-and-baselines.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
