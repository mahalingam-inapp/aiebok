# Capability Decomposition

## Core explanation

Capability decomposition splits intelligence into perception, memory, learning, planning, and action so teams can own, test, and debug each part. Without it, fluent outputs hide which capability failed.

## Example

Incident routing can fail in classification while generation still reads naturally—decomposition exposes the failing box.

## Check your understanding

Draw a capability map and mark which component owns each failure from a real incident postmortem.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Bounded Rationality](../../concepts/cards/bounded-rationality.md)
- [Feedback](../../concepts/cards/feedback.md)
- [Goal Directed Behavior](../../concepts/cards/goal-directed-behavior.md)
- [Rational Agents](../../concepts/cards/rational-agents.md)

## Related chapters

- [01 What Intelligence Means](../../books/01-foundations-of-intelligence/01-what-intelligence-means.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
