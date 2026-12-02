# From Symbols to Statistics

**Lesson ID:** `00-foundations-02`

## Objective

Compare a keyword rule with a rule that uses a verified passenger status. See where a learned model could help and what its output would need to establish.

## Read

- Primary: [From Symbols to Statistics](../books/01-foundations-of-intelligence/02-from-symbols-to-statistics.md)

## Core concepts

- [symbolic AI](../concepts/cards/symbolic-ai.md)
- [expert systems](../concepts/cards/expert-systems.md)
- [knowledge representation](../concepts/cards/knowledge-representation.md)

## Exercise

Add a report with unknown passenger status. Predict its queue and explain who verifies it before dispatch.

## Practice

- [Run the matching lab](../labs/0102-from-symbols-to-statistics.md).

## Check yourself

1. What field controls the second rule?
2. What happens when the field is unknown?
3. How do you test a learned replacement fairly?

??? question "Answer guidance"
    1. Verified passenger status.
    2. Send it to a person for review.
    3. Evaluate on held-out reports and measure field extraction and final routing separately.
