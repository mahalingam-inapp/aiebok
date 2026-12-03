# Position

## Core explanation

Position information tells transformers token order since self-attention is permutation-invariant without it. Methods include sinusoidal, learned, and rotary (RoPE) encodings.

## Example

Rotary embeddings encode relative position in Q/K products for long-context models.

## Check your understanding

Shuffle token order without position encodings and observe catastrophic perplexity increase.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Layer Normalization](../../concepts/cards/layer-normalization.md)
- [Mlp Blocks](../../concepts/cards/mlp-blocks.md)
- [Multi Head Attention](../../concepts/cards/multi-head-attention.md)
- [Residual Connections](../../concepts/cards/residual-connections.md)

## Related chapters

- [03 The Transformer Block](../../books/04-transformers-and-foundation-models/03-the-transformer-block.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
