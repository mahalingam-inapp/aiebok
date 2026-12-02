# Tool Schemas

## Core explanation

Tool schemas define parameter names, types, required fields, and descriptions models use to construct calls. Ambiguous schemas cause systematic argument errors.

## Example

date_iso string format in schema prevents models passing 'next Tuesday' unparseably.

## Check your understanding

Measure argument validation failure rate per tool after schema revision.

## When to use

Use when tasks require multi-step decisions, tool use, or recovery across variable inputs.

## Limits

Skip when a deterministic workflow with fixed steps is clearer and safer.

## Common failure modes

- Runaway loops without step or cost limits
- Tool calls with excessive privilege
- Lost state after partial failures


## Related concepts

- [Function Calling](../../concepts/cards/function-calling.md)
- [Idempotency](../../concepts/cards/idempotency.md)
- [Permissions](../../concepts/cards/permissions.md)
- [Timeouts](../../concepts/cards/timeouts.md)

## Related chapters

- [04 Tools As Capability Boundaries](../../books/07-reasoning-and-tool-use/04-tools-as-capability-boundaries.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
