# The Transformer Block

**Lesson ID:** `03-transformers-03`

## Objective

Compose multi-head attention, feed-forward layers, residual paths, normalization, positional information, and masking.

## Read

- Primary: [The Transformer Block](../books/04-transformers-and-foundation-models/03-the-transformer-block.md)

## Core concepts

- [multi-head attention](../concepts/cards/multi-head-attention.md)
- [residual connections](../concepts/cards/residual-connections.md)
- [layer normalization](../concepts/cards/layer-normalization.md)

## Exercise

Trace the input, per-head scores, and both residual shapes. Repeat with width 12 and three heads, then confirm that changing the last token still leaves earlier outputs unchanged.

## Practice

- [Run the matching lab](../labs/0403-the-transformer-block.md).

## Check yourself

1. A model has hidden width 8 split evenly into two attention heads. What is the width per head?
2. What would a causal mask forbid at position 2?
3. What would a residual connection preserve if its sublayer outputs all zeros?

??? question "Answer guidance"
    1. Four.
    2. Attention to later positions in that sequence.
    3. It passes the input through the residual addition. A separate normalization layer can still change that result.
