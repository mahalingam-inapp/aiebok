# Langsmith

**Purpose:** Reference card for **langsmith** used across AIEBOK books and knowledge areas.

## Core explanation

LangSmith records model-backed application runs as traces, organizes labeled examples in datasets, and records evaluations as experiments. Online evaluators and annotation queues support production feedback.

## Example

A stale policy answer is traced to the retrieval run. Its minimized reproduction becomes a case for the next dataset revision.

## When to use

Use when a team needs to investigate model-backed workflows and compare versions over a fixed dataset.

## When not to use

Keep tenant authorization and release enforcement in the application and delivery pipeline.

## Engineering checklist

- Record trace project, release, dataset, and evaluator revision.

## Evidence of understanding

Inspect nested runs, compare the same cases across release revisions, and hold rollout on a failed critical case.

## Common failure modes

- A good aggregate experiment score hides a critical failure.

## Trade-offs

No mechanism is universal. Compare langsmith against a simpler baseline on normal, boundary, and adversarial cases before adding operational complexity.

## Related study

- [Run the course practicum](../../courses/langsmith-observability-and-evals/index.md)
- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
- Run the matching chapter lab under `labs/` when available
