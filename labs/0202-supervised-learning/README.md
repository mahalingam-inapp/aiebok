# Lab 2.2 — Supervised Learning

## Objective

Run the logistic regression demo. Record its weights, add a small L2 penalty to the gradient, then compare how the weight magnitudes change on the same rows.

## Prerequisites

- Book 2: Machine Learning Systems, chapter 2
- Python 3.10+

## Time estimate

45–60 minutes

## Run

```bash
python main.py
python -m pytest test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../../docs/getting-started/spec-driven-workflow.md).


## Check your understanding

1. Two classifiers have equal overall accuracy. One misses more positive cases. Which error count identifies that difference?
2. Training loss falls while held-out loss rises. What would you compare before adding a larger model?
3. Why should the threshold be held fixed when first comparing two training methods?

??? question "Answer guidance"
    1. False negatives. Also report the denominator of positive cases when comparing recall.
    2. Compare stronger regularization or a simpler model on the same split.
    3. It separates changes in predictions from changes in the action rule. Evaluate threshold changes separately.
