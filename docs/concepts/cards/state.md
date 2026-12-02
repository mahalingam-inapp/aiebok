# State

## Core explanation

State captures variables the system believes true at a point in execution—inventory, user intent, pending approvals. Explicit state enables recovery and verification.

## Example

Agent state tracks current_step, artifacts_created, and budget_remaining across turns.

## Check your understanding

Serialize and deserialize state; resume mid-run and verify identical next action.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Budgets](../../concepts/cards/budgets.md)
- [Dependencies](../../concepts/cards/dependencies.md)
- [Goal Decomposition](../../concepts/cards/goal-decomposition.md)
- [Plan Act Observe](../../concepts/cards/plan-act-observe.md)

## Related chapters

- [02 Planning](../../books/07-reasoning-and-tool-use/02-planning.md)
- [02 The Agent Loop](../../books/08-agent-systems/02-the-agent-loop.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
