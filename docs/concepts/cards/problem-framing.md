# Problem Framing

## Core explanation

Problem framing defines the unit of prediction, target label, decision, population, and time boundary before choosing algorithms. A poorly specified target can make an otherwise accurate model useless for the intended decision.

## Example

Predicting whether a ticket reopens within seven days uses a later yes-or-no label. Summarizing the ticket needs criteria such as whether it preserves the resolution and omits unsupported claims. Both can be evaluated once the outputs and criteria are defined.

## Check your understanding

Write the prediction unit, label definition, and decision rule; verify each is observable in production logs.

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
- [Features And Labels](../../concepts/cards/features-and-labels.md)
- [Sampling](../../concepts/cards/sampling.md)

## Related chapters

- [01 Problems Data And Baselines](../../books/02-machine-learning-systems/01-problems-data-and-baselines.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
