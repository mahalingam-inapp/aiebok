# Leases

## Core explanation

Leases grant temporary exclusive ownership of a resource—document, ticket, shard—preventing duplicate processing. Expired leases must reclaim safely.

## Example

Worker holds 60s lease on ticket; another worker picks up only after lease expiry.

## Check your understanding

Simulate worker death before lease expiry and verify safe reassignment.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Cancellation](../../concepts/cards/cancellation.md)
- [Durable Execution](../../concepts/cards/durable-execution.md)
- [Human Oversight](../../concepts/cards/human-oversight.md)
- [Queues](../../concepts/cards/queues.md)

## Related chapters

- [06 Operating Long Running Agents](../../books/08-agent-systems/06-operating-long-running-agents.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
