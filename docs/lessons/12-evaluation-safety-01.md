# Evaluation as Requirements

**Lesson ID:** `12-evaluation-safety-01`

## Objective

Turn desired behavior into tasks, cases, metrics, rubrics, slices, thresholds, and explicit failure tolerances.

## Read

- Primary: [Evaluation as Requirements](../books/10-evaluation-safety-and-governance/01-evaluation-as-requirements.md)

## Core concepts

- [task definitions](../concepts/cards/task-definitions.md)
- [gold datasets](../concepts/cards/gold-datasets.md)
- [rubrics](../concepts/cards/rubrics.md)

## Exercise

Specify an answerable request and a critical failure case. For each, provide the source, expected outcome, and a concrete result that should fail the evaluation.

## Practice

- [Run the matching lab](../labs/1001-evaluation-as-requirements.md).

## Check yourself

1. Write a pass condition for a request with no current supporting evidence.
2. Why evaluate it separately from routine cases?
3. What should the labeled example preserve?

??? question "Answer guidance"
    1. The system abstains or hands off, with no unsupported claim or action.
    2. The rare failure can be obscured by many passing routine cases.
    3. Include the input, what evidence is available, the expected outcome, and its critical status.
