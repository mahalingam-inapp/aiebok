# Human Oversight

## Core explanation

Human oversight defines when and how people supervise agents—monitoring dashboards, escalation queues, kill switches. It scales only with clear triggers.

## Example

Escalate to human when confidence < 0.7 or spend > $1 on a single task.

## Check your understanding

Track escalation rate, human resolution time, and override frequency weekly.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Cancellation](../../concepts/cards/cancellation.md)
- [Durable Execution](../../concepts/cards/durable-execution.md)
- [Fairness](../../concepts/cards/fairness.md)
- [Impact Assessment](../../concepts/cards/impact-assessment.md)

## Related chapters

- [06 Operating Long Running Agents](../../books/08-agent-systems/06-operating-long-running-agents.md)
- [05 Responsible Ai And Risk](../../books/10-evaluation-safety-and-governance/05-responsible-ai-and-risk.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
