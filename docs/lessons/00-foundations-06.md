# Engineering with Uncertainty

**Lesson ID:** `00-foundations-06`

## Objective

Take the same four report scores and try different dispatch thresholds. Calculate the cost of each policy and see where human review could help.

## Read

- Primary: [Engineering with Uncertainty](../books/01-foundations-of-intelligence/06-engineering-with-uncertainty.md)

## Core concepts

- [calibration](../concepts/cards/calibration.md)
- [decision thresholds](../concepts/cards/decision-thresholds.md)
- [expected cost](../concepts/cards/expected-cost.md)

## Exercise

Double the cost of a missed urgent report. Recalculate the total cost at each threshold and identify which totals changed.

## Practice

- [Run the matching lab](../labs/0106-engineering-with-uncertainty.md).

## Check yourself

1. Which labeled examples are missed at threshold 0.70?
2. Why can't the zero cost at 0.50 prove this threshold will work elsewhere?
3. What evidence is needed for a manual-review route?

??? question "Answer guidance"
    1. The urgent report with score 0.61.
    2. The four cases are a small synthetic fixture used for comparison.
    3. Measure reviewer capacity, turnaround, and errors on cases sent to review.
