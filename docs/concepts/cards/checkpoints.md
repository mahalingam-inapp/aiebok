# Checkpoints

## Core explanation

Checkpoints persist durable agent state so interrupted runs resume without repeating side effects.

## Example

After approval gate, checkpoint stores pending payment until human approves, then continues.

## Check your understanding

Kill run mid-loop, restore checkpoint, verify idempotent tools are not duplicated.

## When to use

Use when tasks require multi-step decisions, tool use, or recovery across variable inputs.

## Limits

Skip when a deterministic workflow with fixed steps is clearer and safer.

## Common failure modes

- Runaway loops without step or cost limits
- Tool calls with excessive privilege
- Lost state after partial failures


## Related concepts

- [Compensation](../../concepts/cards/compensation.md)
- [Data Mixtures](../../concepts/cards/data-mixtures.md)
- [Episodic Memory](../../concepts/cards/episodic-memory.md)
- [Idempotency](../../concepts/cards/idempotency.md)

## Related chapters

- [04 Training Foundation Models](../../books/04-transformers-and-foundation-models/04-training-foundation-models.md)
- [03 Agent Memory And Recovery](../../books/08-agent-systems/03-agent-memory-and-recovery.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
