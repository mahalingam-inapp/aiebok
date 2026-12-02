# Working Memory

## Core explanation

Working memory holds transient state for the current turn—scratchpad notes, intermediate calculations—not durable across sessions. It clears when the task completes.

## Example

A calculator agent keeps running totals in working memory while parsing a multi-step word problem.

## Check your understanding

Verify working memory resets between unrelated tasks in the same session.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Long Term Memory](../../concepts/cards/long-term-memory.md)
- [Memory Retrieval](../../concepts/cards/memory-retrieval.md)
- [Session Memory](../../concepts/cards/session-memory.md)
- [Summarization](../../concepts/cards/summarization.md)

## Related chapters

- [04 Conversation And Memory](../../books/05-prompt-and-context-engineering/04-conversation-and-memory.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
