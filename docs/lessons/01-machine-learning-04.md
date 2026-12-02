# Neural Networks

**Lesson ID:** `01-machine-learning-04`

## Objective

Build the mental model of layers, activations, losses, backpropagation, initialization, normalization, and optimization.

## Read

- Primary: [Neural Networks](../books/02-machine-learning-systems/04-neural-networks.md)

## Core concepts

- [neurons and layers](../concepts/cards/neurons-and-layers.md)
- [activations](../concepts/cards/activations.md)
- [backpropagation](../concepts/cards/backpropagation.md)

## Exercise

Compute the displayed output-weight gradient by hand. Change the target in a copy of the fixture and predict the gradient's sign before running it.

## Practice

- [Run the matching lab](../labs/0204-neural-networks.md).

## Check yourself

1. In the demonstration, the hidden activation is 1.0 and the prediction is 1.3. What gradient does it report for the output weight?
2. An input feature is zero in every training row. What contribution does it make to the first-layer weight gradients?
3. What would expose a train–serve mismatch on that feature?

??? question "Answer guidance"
    1. 0.6 in the supplied fixture.
    2. Its contribution is zero for the data loss. Weight decay may still change the weights.
    3. Compare feature values and null rates on the same raw examples processed by training and serving.
