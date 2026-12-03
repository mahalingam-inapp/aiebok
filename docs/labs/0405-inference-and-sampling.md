# Lab 4.5 — Inference and Sampling

## Objective

Keep logits fixed and compare probabilities at temperatures 0.5 and 2.0. Then try equal logits and predict whether temperature will change the probabilities.

## Prerequisites

Book [Transformers and Foundation Models](../books/04-transformers-and-foundation-models/index.md), chapter 5.

## Run

```bash
python labs/0405-inference-and-sampling/main.py
python -m pytest labs/0405-inference-and-sampling/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. The logits are fixed. What happens to the leading token's probability when temperature falls?
2. What is cached during autoregressive decoding?
3. What is a deterministic token-selection baseline under fixed logits?

??? question "Answer guidance"
    1. It increases when there is a unique largest logit.
    2. Keys and values for prior tokens in the same sequence. Reusing prefixes across separate requests is an additional optimization.
    3. Greedy selection takes the maximum at each step with a defined tie-break.
