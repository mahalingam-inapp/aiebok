# Lab 2.4 — Neural Networks

## Objective

Compute the displayed output-weight gradient by hand. Change the target in a copy of the fixture and predict the gradient's sign before running it.

## Prerequisites

Book [Machine Learning Systems](../books/02-machine-learning-systems/index.md), chapter 4.

## Run

```bash
python labs/0204-neural-networks/main.py
python -m pytest labs/0204-neural-networks/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. In the demonstration, the hidden activation is 1.0 and the prediction is 1.3. What gradient does it report for the output weight?
2. An input feature is zero in every training row. What contribution does it make to the first-layer weight gradients?
3. What would expose a train–serve mismatch on that feature?

??? question "Answer guidance"
    1. 0.6 in the supplied fixture.
    2. Its contribution is zero for the data loss. Weight decay may still change the weights.
    3. Compare feature values and null rates on the same raw examples processed by training and serving.
