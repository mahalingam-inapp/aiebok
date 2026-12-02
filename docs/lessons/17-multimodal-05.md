# Long Context, World Models, and Continual Learning

**Lesson ID:** `17-multimodal-05`

## Objective

Examine active directions without mistaking larger demonstrations for solved engineering problems.

## Read

- Primary: [Long Context, World Models, and Continual Learning](../books/13-multimodal-and-frontier-systems/05-long-context-world-models-and-continual-learning.md)

## Core concepts

- [long context](../concepts/cards/long-context.md)
- [world models](../concepts/cards/world-models.md)
- [continual learning](../concepts/cards/continual-learning.md)

## Exercise

Compare the workbook's fixture options on the same request. Add a restart requirement and identify which option exposes saved state for inspection.

## Practice

- [Run the matching lab](../labs/1305-long-context-world-models-and-continual-lea.md).

## Check yourself

1. The fixture assigns retrieval quality 0.91 and long context 0.88. Does this establish which wins in production?
2. Which workload might need explicit persistent state?
3. What must a fresh-policy comparison hold fixed?

??? question "Answer guidance"
    1. No. The numbers illustrate trade-offs and need measurement on the intended workload.
    2. Use persistent state for a workflow that must resume or inspect prior decisions across sessions.
    3. Use the same authorized source revisions and requests, and compare accuracy, latency, and cost.
