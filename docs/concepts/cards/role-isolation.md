# Role Isolation

## Core explanation

Role isolation restricts each agent to tools and data matching its role, limiting blast radius of compromise or error.

## Example

Billing agent cannot access HR records even if prompt requests it.

## Check your understanding

Attempt cross-role tool access in tests and expect hard denial.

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
- [Shared State](../../concepts/cards/shared-state.md)

## Related chapters

- [05 Multi Agent Systems](../../books/08-agent-systems/05-multi-agent-systems.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
