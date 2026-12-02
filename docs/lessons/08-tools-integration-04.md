# Reasoning as Search

**Lesson ID:** `08-tools-integration-04`

## Objective

Separate recall from deliberate search and study decomposition, candidate generation, backtracking, and stopping.

## Read

- Primary: [Reasoning as Search](../books/07-reasoning-and-tool-use/01-reasoning-as-search.md)

## Core concepts

- [decomposition](../concepts/cards/decomposition.md)
- [search](../concepts/cards/search.md)
- [backtracking](../concepts/cards/backtracking.md)

## Exercise

Run the bounded-search example at the supplied budget and a smaller one. Record what was expanded, what remains, and how you would distinguish partial progress from success.

## Practice

- [Run the matching lab](../labs/0701-reasoning-as-search.md).

## Check yourself

1. A researcher can follow only three evidence links. What should count toward the budget?
2. What should the workflow do when none of those links resolves the question?
3. What two cases would reveal whether branching helps?

??? question "Answer guidance"
    1. Count each attempted expansion or tool call according to the stated contract.
    2. Return the best verified partial evidence or an explicit unresolved result.
    3. Compare an easy case answered by the first source and a case with conflicting or incomplete first evidence.
