# Queues

## Core explanation

Queues decouple agent work submission from processing, smoothing load and enabling retries. Poison messages need dead-letter handling.

## Example

Approval tasks queue while humans respond; workers poll with backoff.

## Check your understanding

Measure queue depth p95 and time-to-drain under 2× normal submit rate.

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
- [Leases](../../concepts/cards/leases.md)

## Related chapters

- [06 Operating Long Running Agents](../../books/08-agent-systems/06-operating-long-running-agents.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
