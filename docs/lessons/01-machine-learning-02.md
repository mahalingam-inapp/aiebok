# Supervised Learning

**Lesson ID:** `01-machine-learning-02`

## Objective

Understand regression and classification as function approximation under a chosen loss. Connect linear models, trees, and neural networks through their assumptions.

## Read

- Primary: [Supervised Learning](../books/02-machine-learning-systems/02-supervised-learning.md)

## Core concepts

- [regression](../concepts/cards/regression.md)
- [classification](../concepts/cards/classification.md)
- [loss functions](../concepts/cards/loss-functions.md)

## Exercise

Run the logistic regression demo. Record its weights, add a small L2 penalty to the gradient, then compare how the weight magnitudes change on the same rows.

## Practice

- [Run the matching lab](../labs/0202-supervised-learning.md).

## Check yourself

1. Two classifiers have equal overall accuracy. One misses more positive cases. Which error count identifies that difference?
2. Training loss falls while held-out loss rises. What would you compare before adding a larger model?
3. Why should the threshold be held fixed when first comparing two training methods?

??? question "Answer guidance"
    1. False negatives. Also report the denominator of positive cases when comparing recall.
    2. Compare stronger regularization or a simpler model on the same split.
    3. It separates changes in predictions from changes in the action rule. Evaluate threshold changes separately.
