# Contextual Bandits

## Core explanation

A contextual bandit chooses an action given observed context and receives feedback for the chosen action. The action can affect which outcome is observed, so the same log lacks counterfactual rewards for the other actions.

## Example

A synthetic queue chooses one of two reminder policies per ticket and records the eligible options, action, probability and outcome.

## Check your understanding

Check action support, selection probabilities, feedback delay and evaluation uncertainty before comparing policies.

## When to use

Use for repeated one-step choices with observable feedback.

## Limits

Use a sequential model when choices materially change future states and rewards.

## Common failure modes

- Selection probabilities are missing or detached from the policy version.

## Implementation check

- Log the eligible actions, selected action, propensity and outcome.


## Related study

- [Run the course practicum](../../courses/decision-models-and-policies/index.md)
- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
