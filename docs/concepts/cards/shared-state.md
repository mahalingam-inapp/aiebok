# Shared State

## Core explanation

Shared state stores variables visible to multiple agents—task boards, evidence pools. Consistency requires versioning or transactional updates.

## Example

Research evidence store accumulates URLs all workers cite; stale entries need TTL.

## Check your understanding

Verify concurrent writes do not lose updates using version counters or locks.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Consensus](../../concepts/cards/consensus.md)
- [Coordination](../../concepts/cards/coordination.md)
- [Delegation](../../concepts/cards/delegation.md)
- [Role Isolation](../../concepts/cards/role-isolation.md)

## Related chapters

- [05 Multi Agent Systems](../../books/08-agent-systems/05-multi-agent-systems.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
