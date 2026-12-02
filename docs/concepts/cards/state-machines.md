# State Machines

## Core explanation

State machines model allowed statuses and transitions explicitly, making illegal steps unrepresentable. They clarify where agents pause, resume, or terminate.

## Example

Ticket automation states: open → pending_approval → resolved with defined transition triggers.

## Check your understanding

Draw state diagram and verify code rejects all undefined transitions in tests.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Agency](../../concepts/cards/agency.md)
- [Autonomy](../../concepts/cards/autonomy.md)
- [Control](../../concepts/cards/control.md)
- [Workflows](../../concepts/cards/workflows.md)

## Related chapters

- [01 Agent Or Workflow](../../books/08-agent-systems/01-agent-or-workflow.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
