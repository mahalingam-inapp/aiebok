# Agency

## Core explanation

Agency is goal-directed action selection in a loop—observe, decide, act—rather than a single model call. It implies autonomy bounded by policy, tools, and termination rules.

## Example

An agent chooses which tool to call next based on observations, unlike a fixed workflow script.

## Check your understanding

Compare task completion on variable inputs between scripted workflow and agent with same tools.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Autonomy](../../concepts/cards/autonomy.md)
- [Control](../../concepts/cards/control.md)
- [State Machines](../../concepts/cards/state-machines.md)
- [Workflows](../../concepts/cards/workflows.md)

## Related chapters

- [01 Agent Or Workflow](../../books/08-agent-systems/01-agent-or-workflow.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
