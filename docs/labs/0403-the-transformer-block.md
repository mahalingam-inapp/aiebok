# Lab 4.3 — The Transformer Block

## Objective

Trace the input, per-head scores, and both residual shapes. Repeat with width 12 and three heads, then confirm that changing the last token still leaves earlier outputs unchanged.

## Prerequisites

Book [Transformers and Foundation Models](../books/04-transformers-and-foundation-models/index.md), chapter 3.

## Run

```bash
python labs/0403-the-transformer-block/main.py
python -m pytest labs/0403-the-transformer-block/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. A model has hidden width 8 split evenly into two attention heads. What is the width per head?
2. What would a causal mask forbid at position 2?
3. What would a residual connection preserve if its sublayer outputs all zeros?

??? question "Answer guidance"
    1. Four.
    2. Attention to later positions in that sequence.
    3. It passes the input through the residual addition. A separate normalization layer can still change that result.
