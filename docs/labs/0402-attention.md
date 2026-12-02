# Lab 4.2 — Attention

## Objective

Run the attention example and compute the weighted value by hand. Change which key is masked, then record the output and the masked key's weight.

## Prerequisites

Book [Transformers and Foundation Models](../books/04-transformers-and-foundation-models/index.md), chapter 2.

## Run

```bash
python labs/0402-attention/main.py
python -m pytest labs/0402-attention/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. For two values 2 and 8 with attention weights 0.25 and 0.75, what is the output?
2. What changes if the second position is masked before computing softmax?
3. Why divide dot-product logits by the square root of key dimension?

??? question "Answer guidance"
    1. 0.25 × 2 + 0.75 × 8 = 6.5.
    2. The second weight is zero and the first is one, giving 2.
    3. It counteracts the typical growth in logit scale with dimension and reduces premature concentration of the softmax.
