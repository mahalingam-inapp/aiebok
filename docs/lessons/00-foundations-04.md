# The Mathematics Engineers Need

**Lesson ID:** `00-foundations-04`

## Objective

Compare three document vectors to the same query. Calculate which scores depend on a vector's length, then use small examples to connect the math to engineering decisions.

## Read

- Primary: [The Mathematics Engineers Need](../books/01-foundations-of-intelligence/04-the-mathematics-engineers-need.md)

## Core concepts

- [vectors](../concepts/cards/vectors.md)
- [matrix transformations](../concepts/cards/matrix-transformations.md)
- [probability](../concepts/cards/probability.md)

## Exercise

Double vector A while holding Q fixed. Calculate dot product and cosine, then confirm both in Python.

## Practice

- [Run the matching lab](../labs/0104-the-mathematics-engineers-need.md).

## Check yourself

1. Calculate the dot product of Q = (2, 1) and A = (2, 0).
2. What happens to cosine when A is doubled?
3. What happens for a zero vector?

??? question "Answer guidance"
    1. 4.
    2. The direction stays the same, so the cosine is unchanged.
    3. There is no direction, so return a missing similarity.
