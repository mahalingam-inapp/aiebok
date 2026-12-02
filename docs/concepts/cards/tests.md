# Tests

## Core explanation

Tests provide executable specifications for tools, plans, and outputs in reasoning pipelines. They turn vague correctness into pass/fail signals.

## Example

A migration plan test asserts rollback step exists before destructive changes.

## Check your understanding

Run test suite on every candidate plan and require 100% pass before execution.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Best Of N](../../concepts/cards/best-of-n.md)
- [Critique](../../concepts/cards/critique.md)
- [Self Consistency](../../concepts/cards/self-consistency.md)
- [Verifiers](../../concepts/cards/verifiers.md)

## Related chapters

- [03 Verification And Critique](../../books/07-reasoning-and-tool-use/03-verification-and-critique.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
