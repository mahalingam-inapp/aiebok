# Langsmith

## Core explanation

LangSmith records model-backed application runs as traces, organizes labeled examples in datasets, and records evaluations as experiments. Online evaluators and annotation queues support production feedback.

## Example

A stale policy answer is traced to the retrieval run. Its minimized reproduction becomes a case for the next dataset revision.

## Check your understanding

Inspect nested runs, compare the same cases across release revisions, and hold rollout on a failed critical case.

## When to use

Use when a team needs to investigate model-backed workflows and compare versions over a fixed dataset.

## Limits

Keep tenant authorization and release enforcement in the application and delivery pipeline.

## Common failure modes

- A good aggregate experiment score hides a critical failure.

## Implementation check

- Record trace project, release, dataset, and evaluator revision.


## Related study

- [Run the course practicum](../../courses/langsmith-observability-and-evals/index.md)
- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
