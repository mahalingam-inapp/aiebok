# Unsupervised and Representation Learning

**Lesson ID:** `01-machine-learning-03`

## Objective

Use unlabeled data to discover structure, compress observations, and learn reusable representations.

## Read

- Primary: [Unsupervised and Representation Learning](../books/02-machine-learning-systems/03-unsupervised-and-representation-learning.md)

## Core concepts

- [clustering](../concepts/cards/clustering.md)
- [dimensionality reduction](../concepts/cards/dimensionality-reduction.md)
- [autoencoders](../concepts/cards/autoencoders.md)

## Exercise

Run the term-vector example. Add another synthetic ticket to each group and compare dot products with and without a shared boilerplate term.

## Practice

- [Run the matching lab](../labs/0203-unsupervised-and-representation-learning.md).

## Check yourself

1. Two ticket vectors have dot product zero. What does that tell you about their coordinates?
2. All tickets from one source cluster together. How could you test whether boilerplate drove the result?
3. What would establish that a cluster is useful for routing?

??? question "Answer guidance"
    1. They are orthogonal if both are nonzero. In the bag-of-words fixture, they share no represented terms.
    2. Remove source boilerplate, keep the tickets fixed, and compare assignments.
    3. Check assignments against independently labeled destinations and compare with an existing routing rule.
