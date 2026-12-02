# Planning

**Lesson ID:** `08-tools-integration-05`

## Objective

Represent goals, prerequisites, steps, dependencies, state, uncertainty, and replanning without confusing a plausible plan with execution.

## Read

- Primary: [Planning](../books/07-reasoning-and-tool-use/02-planning.md)

## Core concepts

- [goal decomposition](../concepts/cards/goal-decomposition.md)
- [plan representation](../concepts/cards/plan-representation.md)
- [dependencies](../concepts/cards/dependencies.md)

## Exercise

Run the plan verifier with the steps in order, then swap two dependent steps. Add a missing-source test and record which condition prevents execution.

## Practice

- [Run the matching lab](../labs/0702-planning.md).

## Check yourself

1. A plan reads a policy, checks its version, then compares it. Is a complete list of all three steps sufficient?
2. What defect does swapping the comparison and the version check introduce?
3. What if execution discovers that the policy cannot be read?

??? question "Answer guidance"
    1. No. The order and prerequisites must be valid.
    2. Comparison uses evidence whose version has yet to be verified.
    3. Stop, ask for authorized evidence, or replan around a permitted source.
