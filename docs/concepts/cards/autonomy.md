# Autonomy

## Core explanation

Autonomy is how much discretion the system has to choose actions without human approval. More autonomy demands stronger evals, budgets, and rollback.

## Example

Auto-closing duplicate tickets is low autonomy; auto-issuing refunds is high and needs gates.

## Check your understanding

Document autonomy level per action type and map each to required approval policy.

## When to use

Use when tasks require multi-step decisions, tool use, or recovery across variable inputs.

## Limits

Skip when a deterministic workflow with fixed steps is clearer and safer.

## Common failure modes

- Runaway loops without step or cost limits
- Tool calls with excessive privilege
- Lost state after partial failures


## Related concepts

- [Agency](../../concepts/cards/agency.md)
- [Control](../../concepts/cards/control.md)
- [State Machines](../../concepts/cards/state-machines.md)
- [Workflows](../../concepts/cards/workflows.md)

## Related chapters

- [01 Agent Or Workflow](../../books/08-agent-systems/01-agent-or-workflow.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
