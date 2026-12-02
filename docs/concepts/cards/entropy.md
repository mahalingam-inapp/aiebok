# Entropy

## Core explanation

Entropy measures uncertainty or information content in a distribution—high when outcomes are evenly spread, low when one dominates. It guides feature selection, decision trees, and regularization.

## Example

A classifier with 95% softmax mass on one class is low-entropy and cheap to trust for routing; a flat distribution signals ambiguity worth escalating.

## Check your understanding

Compute entropy for a sharp and a flat softmax vector and tie each to an operational action.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Gradient Descent](../../concepts/cards/gradient-descent.md)
- [Matrix Transformations](../../concepts/cards/matrix-transformations.md)
- [Probability](../../concepts/cards/probability.md)
- [Vectors](../../concepts/cards/vectors.md)

## Related chapters

- [04 The Mathematics Engineers Need](../../books/01-foundations-of-intelligence/04-the-mathematics-engineers-need.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
