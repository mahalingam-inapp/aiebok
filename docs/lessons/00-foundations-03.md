# Search, Planning, and Decisions

**Lesson ID:** `00-foundations-03`

## Objective

Draw a station as a graph. Calculate the fastest route and see how a locked gate changes the answer.

## Read

- Primary: [Search, Planning, and Decisions](../books/01-foundations-of-intelligence/03-search-planning-and-decisions.md)

## Core concepts

- [state spaces](../concepts/cards/state-spaces.md)
- [breadth-first search](../concepts/cards/breadth-first-search.md)
- [A*](../concepts/cards/a.md)

## Exercise

Keep the gate locked and lower the Detour travel time to 9 minutes. Predict and check the chosen route. Compare hop count with travel time.

## Practice

- [Run the matching lab](../labs/0103-search-planning-and-decisions.md).

## Check yourself

1. Which route wins when the gate is locked and minutes are the objective?
2. Why does the shortest-hop route differ?
3. What result should a disconnected graph return?

??? question "Answer guidance"
    1. Ramp–Passage, at 10 minutes.
    2. Detour has fewer edges but a larger total cost.
    3. No route, so the caller can seek an alternative.
