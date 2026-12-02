# Problems, Data, and Baselines

**Lesson ID:** `01-machine-learning-01`

## Objective

Frame an ML task before choosing an algorithm. Define the unit of prediction, target, decision, population, time boundary, data availability, and a simple baseline.

## Read

- Primary: [Problems, Data, and Baselines](../books/02-machine-learning-systems/01-problems-data-and-baselines.md)

## Core concepts

- [problem framing](../concepts/cards/problem-framing.md)
- [features and labels](../concepts/cards/features-and-labels.md)
- [sampling](../concepts/cards/sampling.md)

## Exercise

Draw a split for six synthetic tickets, two of which share an incident ID. Reserve the newest incident and show which features exist before a new ticket is routed.

## Practice

- [Run the matching lab](../labs/0201-problems-data-and-baselines.md).

## Check yourself

1. Four of six tickets are routine. What accuracy does always predicting routine achieve?
2. A feature records which team closed the ticket. Can you use it to predict the queue at intake?
3. How should you split data if copies of a ticket share one incident ID?

??? question "Answer guidance"
    1. Four out of six, or about 67%.
    2. No. The closing team is recorded after the prediction.
    3. Keep all copies of an incident together. Use later incidents to test performance on future traffic.
