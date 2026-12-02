# Learning and Generalization

**Lesson ID:** `00-foundations-05`

## Objective

Fit two predictors to three queue sizes, then compare their forecasts for larger queues. See how a change in staffing can disrupt a good fit.

## Read

- Primary: [Learning and Generalization](../books/01-foundations-of-intelligence/05-learning-and-generalization.md)

## Core concepts

- [training](../concepts/cards/training.md)
- [inference](../concepts/cards/inference.md)
- [generalization](../concepts/cards/generalization.md)

## Exercise

Change the observed time at holdout queue size five from 10 to 15 minutes. Recompute the fitted line's holdout error.

## Practice

- [Run the matching lab](../labs/0105-learning-and-generalization.md).

## Check yourself

1. Which inputs were held out?
2. Why did the lookup fail on them?
3. What harder split would you try with real data?

??? question "Answer guidance"
    1. Queue sizes four and five.
    2. They were never keys in the lookup.
    3. Hold out a later period or an unseen station.
