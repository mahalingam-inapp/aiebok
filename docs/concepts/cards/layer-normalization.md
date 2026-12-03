# Layer Normalization

## Core explanation

Layer normalization computes the mean and variance across one example's selected feature dimensions. In a transformer it typically normalizes each token vector across its hidden width, with learned scale and offset in the full layer.

## Example

For a width-eight residual stream, normalize eight values at each token position. No statistic combines earlier and later positions.

## Check your understanding

Check that normalization preserves width and that changing a future token cannot alter the normalized features of an earlier token.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Mlp Blocks](../../concepts/cards/mlp-blocks.md)
- [Multi Head Attention](../../concepts/cards/multi-head-attention.md)
- [Position](../../concepts/cards/position.md)
- [Residual Connections](../../concepts/cards/residual-connections.md)

## Related chapters

- [03 The Transformer Block](../../books/04-transformers-and-foundation-models/03-the-transformer-block.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
