# LLMOps

**Lesson ID:** `14-infrastructure-03`

## Objective

Version prompts, models, data, and evals; trace requests; monitor quality and cost; canary, roll back, and respond to incidents.

## Read

- Primary: [LLMOps](../books/11-training-serving-and-ai-operations/06-llmops.md)

## Core concepts

- [tracing](../concepts/cards/tracing.md)
- [versioning](../concepts/cards/versioning.md)
- [continuous evaluation](../concepts/cards/continuous-evaluation.md)

## Exercise

Replay the rollback example at two candidate scores. Record the selected version, the gate result, and the request you would use to verify recovery.

## Practice

- [Run the matching lab](../labs/1106-llmops.md).

## Check yourself

1. Candidate quality falls six points in the example. What action does the fixture take?
2. Which fields help explain the rollback without storing full request content?
3. Which request would you replay after restoring the previous version?

??? question "Answer guidance"
    1. It rolls back.
    2. Use approved identifiers, configuration versions, latency, and failure stages.
    3. Replay the failed case and a routine case to check both recovery and ordinary service.
