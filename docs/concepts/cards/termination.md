# Termination

## Core explanation

Termination criteria stop search, agent loops, or generation when goals are met, budgets exhausted, or progress stalls. Without them, systems loop indefinitely.

## Example

Stop after five tool calls, success, or three consecutive no-progress iterations.

## Check your understanding

Verify 100% of test runs halt within max_steps and document stop reason distribution.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Backtracking](../../concepts/cards/backtracking.md)
- [Budgets](../../concepts/cards/budgets.md)
- [Decomposition](../../concepts/cards/decomposition.md)
- [Heuristics](../../concepts/cards/heuristics.md)

## Related chapters

- [01 Reasoning As Search](../../books/07-reasoning-and-tool-use/01-reasoning-as-search.md)
- [02 The Agent Loop](../../books/08-agent-systems/02-the-agent-loop.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
