# Attention

**Lesson ID:** `03-transformers-02`

## Objective

Build attention from queries, keys, values, similarity scores, normalization, and weighted aggregation.

## Read

- Primary: [Attention](../books/04-transformers-and-foundation-models/02-attention.md)

## Core concepts

- [queries](../concepts/cards/queries.md)
- [keys](../concepts/cards/keys.md)
- [values](../concepts/cards/values.md)

## Exercise

Run the attention example and compute the weighted value by hand. Change which key is masked, then record the output and the masked key's weight.

## Practice

- [Run the matching lab](../labs/0402-attention.md).

## Check yourself

1. For two values 2 and 8 with attention weights 0.25 and 0.75, what is the output?
2. What changes if the second position is masked before computing softmax?
3. Why divide dot-product logits by the square root of key dimension?

??? question "Answer guidance"
    1. 0.25 × 2 + 0.75 × 8 = 6.5.
    2. The second weight is zero and the first is one, giving 2.
    3. It counteracts the typical growth in logit scale with dimension and reduces premature concentration of the softmax.
