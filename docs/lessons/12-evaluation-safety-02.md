# Metrics and Human Judgment

**Lesson ID:** `12-evaluation-safety-02`

## Objective

Combine exact metrics, semantic similarity, pairwise comparison, human review, LLM judges, calibration, and uncertainty.

## Read

- Primary: [Metrics and Human Judgment](../books/10-evaluation-safety-and-governance/02-metrics-and-human-judgment.md)

## Core concepts

- [deterministic metrics](../concepts/cards/deterministic-metrics.md)
- [human evaluation](../concepts/cards/human-evaluation.md)
- [LLM judges](../concepts/cards/llm-judges.md)

## Exercise

Apply a small rubric to four paired reviews. Calculate raw agreement and write one clarified rule that resolves an actual disagreement.

## Practice

- [Run the matching lab](../labs/1002-metrics-and-human-judgment.md).

## Check yourself

1. Two reviewers agree on two out of four independent ratings. What raw agreement should you report?
2. Does that alone tell you their labels are correct?
3. What would you do before using the rubric as a release gate?

??? question "Answer guidance"
    1. 50%. Report the sample size.
    2. No. Both may interpret the rule incorrectly, and raw agreement depends on label frequency.
    3. Resolve disagreements against reference evidence, revise the rubric, and retest on fresh cases.
