# Function Calling

## Core explanation

Function calling lets models emit structured invocations with typed arguments that runtime code validates and executes.

## Example

Searching internal docs via a read-only tool returns live titles instead of hallucinated links.

## Check your understanding

Fuzz tool arguments and confirm unauthorized calls fail before side effects.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Idempotency](../../concepts/cards/idempotency.md)
- [Permissions](../../concepts/cards/permissions.md)
- [Timeouts](../../concepts/cards/timeouts.md)
- [Tool Schemas](../../concepts/cards/tool-schemas.md)

## Related chapters

- [04 Tools As Capability Boundaries](../../books/07-reasoning-and-tool-use/04-tools-as-capability-boundaries.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
