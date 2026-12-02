# Decomposition

## Core explanation

Decomposition breaks complex tasks into subtasks with clearer stopping criteria and verifiable intermediate results. It enables parallel work and localized retries.

## Example

Research splits into search, read, synthesize, and cite—each subtask has its own eval.

## Check your understanding

Compare success rate on compound tasks with monolithic prompts versus explicit decomposition.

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
- [Heuristics](../../concepts/cards/heuristics.md)
- [Search](../../concepts/cards/search.md)
- [Termination](../../concepts/cards/termination.md)

## Related chapters

- [01 Reasoning As Search](../../books/07-reasoning-and-tool-use/01-reasoning-as-search.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
