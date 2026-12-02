# Dependencies

## Core explanation

Dependencies constrain execution order—step B requires output or state from step A. Violating them causes flaky failures or data corruption.

## Example

Sending customer emails before database migration commits references wrong product IDs.

## Check your understanding

Topological sort the plan and simulate; flag any out-of-order execution.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Goal Decomposition](../../concepts/cards/goal-decomposition.md)
- [Plan Representation](../../concepts/cards/plan-representation.md)
- [Replanning](../../concepts/cards/replanning.md)
- [State](../../concepts/cards/state.md)

## Related chapters

- [02 Planning](../../books/07-reasoning-and-tool-use/02-planning.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
