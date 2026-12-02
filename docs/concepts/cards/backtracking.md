# Backtracking

## Core explanation

Backtracking abandons partial solutions that fail constraints and returns to earlier choices. Essential when early greedy decisions lock in errors.

## Example

If tool call returns 404, backtrack to alternate query formulation instead of hallucinating data.

## Check your understanding

Log backtrack events and measure recovery rate on injected tool failures.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Decomposition](../../concepts/cards/decomposition.md)
- [Heuristics](../../concepts/cards/heuristics.md)
- [Search](../../concepts/cards/search.md)
- [Termination](../../concepts/cards/termination.md)

## Related chapters

- [01 Reasoning As Search](../../books/07-reasoning-and-tool-use/01-reasoning-as-search.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
