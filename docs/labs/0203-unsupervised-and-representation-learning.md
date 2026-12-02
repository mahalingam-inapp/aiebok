# Lab 2.3 — Unsupervised and Representation Learning

## Objective

Run the term-vector example. Add another synthetic ticket to each group and compare dot products with and without a shared boilerplate term.

## Prerequisites

Book [Machine Learning Systems](../books/02-machine-learning-systems/index.md), chapter 3.

## Run

```bash
python labs/0203-unsupervised-and-representation-learning/main.py
python -m pytest labs/0203-unsupervised-and-representation-learning/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. Two ticket vectors have dot product zero. What does that tell you about their coordinates?
2. All tickets from one source cluster together. How could you test whether boilerplate drove the result?
3. What would establish that a cluster is useful for routing?

??? question "Answer guidance"
    1. They are orthogonal if both are nonzero. In the bag-of-words fixture, they share no represented terms.
    2. Remove source boilerplate, keep the tickets fixed, and compare assignments.
    3. Check assignments against independently labeled destinations and compare with an existing routing rule.
