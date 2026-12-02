# Evaluation and Error Analysis

**Lesson ID:** `01-machine-learning-05`

## Objective

Choose metrics from the decision context, estimate uncertainty, inspect slices, and turn mistakes into the next experiment.

## Read

- Primary: [Evaluation and Error Analysis](../books/02-machine-learning-systems/05-evaluation-and-error-analysis.md)

## Core concepts

- [confusion matrix](../concepts/cards/confusion-matrix.md)
- [precision and recall](../concepts/cards/precision-and-recall.md)
- [calibration](../concepts/cards/calibration.md)

## Exercise

Use the demonstration's overall and group B counts. Model a lower cutoff by moving two group B false negatives to true positives and three true negatives to false positives. Update both group B and overall counts, then recompute precision and recall.

## Practice

- [Run the matching lab](../labs/0205-evaluation-and-error-analysis.md).

## Check yourself

1. In a group of 20 urgent reports, a classifier finds 15. What is recall for that group?
2. If reports scored near 0.8 turn out urgent only half the time, what problem does that show?
3. What would lowering the threshold generally do to misses and false alarms on the same cases?

??? question "Answer guidance"
    1. 15 divided by 20, or 75%.
    2. The scores overestimate the observed event rate in that group.
    3. It can recover missed urgent reports and can raise false alarms. Recount both at the new threshold.
