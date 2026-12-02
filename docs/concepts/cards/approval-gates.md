# Approval Gates

## Core explanation

Approval gates pause execution until authorized humans confirm high-impact actions. They convert autonomy into supervised autonomy.

## Example

Production deploy agent waits for manager click before kubectl apply.

## Check your understanding

Verify gate cannot be bypassed via prompt injection or direct tool URL.

## When to use

Use when tasks require multi-step decisions, tool use, or recovery across variable inputs.

## Limits

Skip when a deterministic workflow with fixed steps is clearer and safer.

## Common failure modes

- Runaway loops without step or cost limits
- Tool calls with excessive privilege
- Lost state after partial failures


## Related concepts

- [Planner Executor](../../concepts/cards/planner-executor.md)
- [Reviewer](../../concepts/cards/reviewer.md)
- [Routing](../../concepts/cards/routing.md)
- [Supervisor Worker](../../concepts/cards/supervisor-worker.md)

## Related chapters

- [04 Agent Patterns](../../books/08-agent-systems/04-agent-patterns.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
