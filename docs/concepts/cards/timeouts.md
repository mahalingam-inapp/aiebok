# Timeouts

## Core explanation

Timeouts cap how long tools or model calls may run before cancellation. They prevent hung workflows from blocking resources indefinitely.

## Example

A 30-second web search timeout returns partial results instead of freezing the agent.

## Check your understanding

Inject slow tool responses and verify cancellation within configured timeout ± slack.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Function Calling](../../concepts/cards/function-calling.md)
- [Idempotency](../../concepts/cards/idempotency.md)
- [Permissions](../../concepts/cards/permissions.md)
- [Tool Schemas](../../concepts/cards/tool-schemas.md)

## Related chapters

- [04 Tools As Capability Boundaries](../../books/07-reasoning-and-tool-use/04-tools-as-capability-boundaries.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
