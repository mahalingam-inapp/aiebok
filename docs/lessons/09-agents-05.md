# Multi-Agent Systems

**Lesson ID:** `09-agents-05`

## Objective

Study delegation, role boundaries, communication, shared state, consensus, conflict, security, and why many tasks do not need multiple agents.

## Read

- Primary: [Multi-Agent Systems](../books/08-agent-systems/05-multi-agent-systems.md)

## Core concepts

- [delegation](../concepts/cards/delegation.md)
- [coordination](../concepts/cards/coordination.md)
- [shared state](../concepts/cards/shared-state.md)

## Exercise

Replay the two conflicting policy caps. Add the version and source of each value, and return a review result when there is no controlling source.

## Practice

- [Run the matching lab](../labs/0805-multi-agent-systems.md).

## Check yourself

1. Two workers report 240 and 300 for one policy cap. Should the aggregator average them?
2. What information makes the disagreement resolvable?
3. What should the system do while the conflict is unresolved?

??? question "Answer guidance"
    1. No. The numbers are competing factual claims.
    2. Record the source version, extracted passage, and worker identity for each.
    3. Withhold the action and send the evidence to review.
