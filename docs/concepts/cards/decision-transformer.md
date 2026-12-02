# Decision Transformer

## Core explanation

Decision Transformer formulates offline reinforcement learning as sequence prediction over returns-to-go, states and actions. An action is conditioned on observed history and a desired return, with no guarantee for desired behavior outside the data distribution.

## Example

A trajectory model trained on cautious scheduling data receives a desired return rarely reached in that data.

## Check your understanding

Evaluate against simple policies on held-out trajectories or a validated simulator, and measure failures under changes in state and action support.

## When to use

Use to study return-conditioned policies when trajectory data cover relevant states and actions.

## Limits

Avoid relying on unreachable target returns or unsupported actions.

## Common failure modes

- Target returns outside the training range produce unreliable actions.

## Implementation check

- Compare with behavior cloning and a simple planner on the same evaluation environments.


## Related study

- [Run the course practicum](../../courses/decision-models-and-policies/index.md)
- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
