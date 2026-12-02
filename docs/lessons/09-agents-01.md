# Agent or Workflow?

**Lesson ID:** `09-agents-01`

## Objective

Define agents by goal-directed action selection in a loop and contrast them with deterministic workflows and single tool calls.

## Read

- Primary: [Agent or Workflow?](../books/08-agent-systems/01-agent-or-workflow.md)

## Core concepts

- [agency](../concepts/cards/agency.md)
- [workflows](../concepts/cards/workflows.md)
- [state machines](../concepts/cards/state-machines.md)

## Exercise

Write a state table for the example workflow with a pause branch for a failed service. Give one concrete observation that would require changing the plan after recovery.

## Practice

- [Run the matching lab](../labs/0801-agent-or-workflow.md).

## Check yourself

1. An onboarding workflow has three known steps. Where would you start?
2. A required account service is down. What does a useful pause record?
3. What justifies adding dynamic planning?

??? question "Answer guidance"
    1. Start with a fixed workflow and explicit branches.
    2. The next step, what succeeded, and who may resume it.
    3. Evidence that valid cases require changing the order or choosing among tools beyond the scripted branches.
