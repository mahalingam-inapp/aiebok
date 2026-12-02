# Prompt and Context Operations

**Lesson ID:** `05-prompt-context-06`

## Objective

Version prompts, trace context, cache safely, run regressions, compare variants, and monitor cost and quality.

## Read

- Primary: [Prompt and Context Operations](../books/05-prompt-and-context-engineering/06-prompt-and-context-operations.md)

## Core concepts

- [prompt versioning](../concepts/cards/prompt-versioning.md)
- [context traces](../concepts/cards/context-traces.md)
- [caching](../concepts/cards/caching.md)

## Exercise

Record the versions and quality change in the rollback example. Change the candidate score, predict which decision changes, and identify the version you would restore.

## Practice

- [Run the matching lab](../labs/0506-prompt-and-context-operations.md).

## Check yourself

1. Candidate v1.4 falls three points in the demonstration. What does the gate decide?
2. Which request details would help isolate a context regression?
3. What should rollback restore so the result can be compared with the old behavior?

??? question "Answer guidance"
    1. The example chooses rollback.
    2. Compare the versions and IDs of the assembled sections, with any permitted diagnostics.
    3. Restore the tested prompt, assembly rules, and any paired model or index versions.
