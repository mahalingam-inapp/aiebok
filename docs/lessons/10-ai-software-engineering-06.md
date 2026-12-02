# Experiments, Adoption, and Value

**Lesson ID:** `10-ai-software-engineering-06`

## Objective

Measure task success, time, correction effort, retention, adoption, cost, risk, and ROI through staged experiments.

## Read

- Primary: [Experiments, Adoption, and Value](../books/09-ai-software-and-product-engineering/06-experiments-adoption-and-value.md)

## Core concepts

- [A/B testing](../concepts/cards/a-b-testing.md)
- [task success](../concepts/cards/task-success.md)
- [adoption](../concepts/cards/adoption.md)

## Exercise

Begin with 15% time savings. Run the release gate with one clean result and one with a missed approval rate above the allowed limit. Record the decision and explain whether your time estimate includes review.

## Practice

- [Run the matching lab](../labs/0906-experiments-adoption-and-value.md).

## Check yourself

1. Median task time falls but missed approvals rise. Does the pilot meet a no-missed-approvals guardrail?
2. What comparison exposes whether review time simply moved to a different team?
3. Which result would support a limited expansion?

??? question "Answer guidance"
    1. No. The guardrail blocks expansion.
    2. Include verification, rework, and handoff time for all participating roles.
    3. Show verified gains within the tested workload while every required guardrail passes.
