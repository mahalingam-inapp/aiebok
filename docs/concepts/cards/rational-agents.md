# Rational Agents

## Core explanation

Rational agents choose actions that maximize expected utility toward a goal given perceived state and known constraints. The design question is whether the system's action policy aligns with business utility, not model confidence.

## Example

A lending assistant should prefer declining uncertain high-risk cases when false approvals cost more than false declines.

## Check your understanding

Write the utility function and compare two candidate actions by expected cost, not by response fluency.

## When to use

Use when tasks require multi-step decisions, tool use, or recovery across variable inputs.

## Limits

Skip when a deterministic workflow with fixed steps is clearer and safer.

## Common failure modes

- Runaway loops without step or cost limits
- Tool calls with excessive privilege
- Lost state after partial failures


## Related concepts

- [Bounded Rationality](../../concepts/cards/bounded-rationality.md)
- [Capability Decomposition](../../concepts/cards/capability-decomposition.md)
- [Feedback](../../concepts/cards/feedback.md)
- [Goal Directed Behavior](../../concepts/cards/goal-directed-behavior.md)

## Related chapters

- [01 What Intelligence Means](../../books/01-foundations-of-intelligence/01-what-intelligence-means.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
