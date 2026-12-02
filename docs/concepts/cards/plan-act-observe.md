# Plan Act Observe

## Core explanation

Plan–act–observe separates choosing the next action, executing it, and recording observations that update state.

## Example

Agent plans 'create draft', executes, observes 'draft id=7', then plans verification instead of repeating creation.

## Check your understanding

Log each cycle and show observations change subsequent plans, not identical repeats.

## When to use

Use when tasks require multi-step decisions, tool use, or recovery across variable inputs.

## Limits

Skip when a deterministic workflow with fixed steps is clearer and safer.

## Common failure modes

- Runaway loops without step or cost limits
- Tool calls with excessive privilege
- Lost state after partial failures


## Related concepts

- [Budgets](../../concepts/cards/budgets.md)
- [Reflection](../../concepts/cards/reflection.md)
- [State](../../concepts/cards/state.md)
- [Termination](../../concepts/cards/termination.md)

## Related chapters

- [02 The Agent Loop](../../books/08-agent-systems/02-the-agent-loop.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
