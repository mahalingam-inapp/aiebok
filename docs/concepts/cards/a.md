# A

## Core explanation

A* expands the pending state with the smallest sum of distance traveled and estimated distance to the goal. A consistent heuristic supports settling each state once. With an admissible but inconsistent heuristic, allow cheaper paths to reopen states to preserve optimality.

## Example

On the workbook grid, Manhattan distance helps A* expand 16 cells compared with 18 for BFS. Both take seven moves, and the tied shortest routes differ.

## Check your understanding

Compare expanded node counts for BFS and A* on identical inputs and verify equal path cost.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Breadth First Search](../../concepts/cards/breadth-first-search.md)
- [Heuristics](../../concepts/cards/heuristics.md)
- [Planning](../../concepts/cards/planning.md)
- [State Spaces](../../concepts/cards/state-spaces.md)

## Related chapters

- [03 Search Planning And Decisions](../../books/01-foundations-of-intelligence/03-search-planning-and-decisions.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
