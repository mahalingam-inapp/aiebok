# Operating Long-Running Agents

**Lesson ID:** `09-agents-06`

## Objective

Design durable orchestration, queues, scheduling, leases, approvals, monitoring, incident response, and safe cancellation.

## Read

- Primary: [Operating Long-Running Agents](../books/08-agent-systems/06-operating-long-running-agents.md)

## Core concepts

- [durable execution](../concepts/cards/durable-execution.md)
- [queues](../concepts/cards/queues.md)
- [leases](../concepts/cards/leases.md)

## Exercise

Draw the lease timeline for two simulated workers. Identify when takeover is allowed and demonstrate how the destination prevents a duplicate write.

## Practice

- [Run the matching lab](../labs/0806-operating-long-running-agents.md).

## Check yourself

1. A worker's lease expires while a request is still in flight. May a new worker take over?
2. Why can takeover still produce two writes?
3. How do you test recovery?

??? question "Answer guidance"
    1. Yes, once the queue grants a new lease.
    2. The original worker may still finish. The destination needs idempotency or must reject stale workers.
    3. Interrupt a worker just after a simulated effect, then resume and confirm a single stored result.
