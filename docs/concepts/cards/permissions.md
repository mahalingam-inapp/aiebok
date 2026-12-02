# Permissions

## Core explanation

Permissions bind tools and data access to authenticated identities and roles. Models must not bypass authorization by guessing URLs or parameters.

## Example

delete_user tool requires admin role verified server-side, not in the prompt.

## Check your understanding

Attempt privileged tool calls as low-privilege identity and expect denial.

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
- [Timeouts](../../concepts/cards/timeouts.md)
- [Tool Schemas](../../concepts/cards/tool-schemas.md)

## Related chapters

- [04 Tools As Capability Boundaries](../../books/07-reasoning-and-tool-use/04-tools-as-capability-boundaries.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
