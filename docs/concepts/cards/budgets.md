# Budgets

## Core explanation

Budgets cap tokens, tool calls, wall time, or dollars per task or session. Hard budgets prevent runaway agents and make economics predictable.

## Example

A research agent stops after $0.50 API spend or ten tool calls, whichever comes first.

## Check your understanding

Verify 100% of runs respect budget caps in stress tests with tempting infinite loops.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Cost Quality Curves](../../concepts/cards/cost-quality-curves.md)
- [Latency](../../concepts/cards/latency.md)
- [Plan Act Observe](../../concepts/cards/plan-act-observe.md)
- [Reflection](../../concepts/cards/reflection.md)

## Related chapters

- [06 Reasoning System Economics](../../books/07-reasoning-and-tool-use/06-reasoning-system-economics.md)
- [02 The Agent Loop](../../books/08-agent-systems/02-the-agent-loop.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
