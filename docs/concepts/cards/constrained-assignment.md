# Constrained Assignment

## Core explanation

Constrained assignment optimizes a set of choices together under resource, eligibility or precedence rules. Feasibility and objective value are separate results.

## Example

Two short maintenance jobs can fit together and beat the highest-value single task.

## Check your understanding

Compare feasibility, regret against a small exact solver, and solve time. Report infeasibility as its own outcome.

## When to use

Use when individually promising actions compete for shared capacity or violate combination rules.

## Limits

Use simple ranking when actions are independent and share no relevant constraints.

## Common failure modes

- A greedy choice consumes capacity needed by a higher-value combination.

## Implementation check

- Check feasibility and objective value against a tiny exact reference.


## Related study

- [Run the course practicum](../../courses/decision-models-and-policies/index.md)
- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
