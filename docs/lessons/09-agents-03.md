# Agent Memory and Recovery

**Lesson ID:** `09-agents-03`

## Objective

Manage working state, episodic history, durable checkpoints, resumability, compensation, and idempotent tools.

## Read

- Primary: [Agent Memory and Recovery](../books/08-agent-systems/03-agent-memory-and-recovery.md)

## Core concepts

- [checkpoints](../concepts/cards/checkpoints.md)
- [episodic memory](../concepts/cards/episodic-memory.md)
- [recovery](../concepts/cards/recovery.md)

## Exercise

Copy the example checkpoint and simulate a crash after a successful write. Replay using a stable request key and record how many destination records exist.

## Practice

- [Run the matching lab](../labs/0803-agent-memory-and-recovery.md).

## Check yourself

1. A job crashes after a request was sent. Does an unmarked checkpoint prove the request had no effect?
2. How can the worker resume without issuing a second effect?
3. When might an explicit compensating action be needed?

??? question "Answer guidance"
    1. No. The destination may already have completed it.
    2. Query the destination or reuse a durable idempotency key.
    3. When a completed step must be reversed after a later failure and reversal is safe and authorized.
