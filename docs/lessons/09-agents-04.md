# Agent Patterns

**Lesson ID:** `09-agents-04`

## Objective

Apply planner–executor, supervisor–worker, reviewer, evaluator–optimizer, routing, and human-approval patterns.

## Read

- Primary: [Agent Patterns](../books/08-agent-systems/04-agent-patterns.md)

## Core concepts

- [planner-executor](../concepts/cards/planner-executor.md)
- [supervisor-worker](../concepts/cards/supervisor-worker.md)
- [reviewer](../concepts/cards/reviewer.md)

## Exercise

Compare one workflow with a supervisor and two readers for the same small task. List calls, expected handoffs, and how both approaches check the same final fact.

## Practice

- [Run the matching lab](../labs/0804-agent-patterns.md).

## Check yourself

1. A supervisor delegates retrieval to two workers. What should each worker return?
2. How would an independent reviewer check a critical claim?
3. Which simpler design should the supervisor pattern be compared with?

??? question "Answer guidance"
    1. A scoped result with source IDs and an explicit failure status.
    2. Consult the original authorized evidence and validate the claim against a stated rule.
    3. One workflow using parallel read-only tools and the same final verification.
