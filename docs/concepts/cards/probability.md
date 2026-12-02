# Probability

## Core explanation

Probability quantifies uncertainty over outcomes, enabling expectations, risk calculations, and principled decisions under incomplete information. ML outputs are almost always distributions, not certainties.

## Example

A fraud scorer outputs P(fraud); finance uses that probability with loss asymmetries, not a raw boolean.

## Check your understanding

Convert three model scores to expected cost given asymmetric false-positive and false-negative penalties.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Entropy](../../concepts/cards/entropy.md)
- [Gradient Descent](../../concepts/cards/gradient-descent.md)
- [Matrix Transformations](../../concepts/cards/matrix-transformations.md)
- [Vectors](../../concepts/cards/vectors.md)

## Related chapters

- [04 The Mathematics Engineers Need](../../books/01-foundations-of-intelligence/04-the-mathematics-engineers-need.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
