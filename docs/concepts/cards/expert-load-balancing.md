# Expert Load Balancing

## Core explanation

Expert load balancing controls the concentration of assignments in a sparse layer. Training can influence the router through an auxiliary loss or score adjustments, while serving can change expert placement or replication.

## Example

A burst sends six assignments to an expert whose modeled capacity is four, leaving two unserved despite spare capacity elsewhere.

## Check your understanding

Measure peak assignments, overflow and fallback quality on both balanced inputs and realistic bursts.

## When to use

Use when bursts or recurring request shapes concentrate assignments.

## Limits

Equal assignment counts alone do not establish equal quality or execution cost.

## Common failure modes

- Rerouting reduces overflow but sends tokens to experts that perform poorly on the task.

## Implementation check

- Record rerouted and overflow assignments alongside the original choices.


## Related study

- [Run the course practicum](../../courses/sparse-model-architectures/index.md)
- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
