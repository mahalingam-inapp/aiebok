# Temperature

## Core explanation

Divide logits by a positive temperature before softmax. A lower temperature concentrates probability on the highest logits. A higher temperature spreads it more evenly. Greedy decoding picks a maximum directly.

## Example

Temperature 0.2 keeps support answers stable; 1.2 increases phrasing variety for marketing copy.

## Check your understanding

Plot entropy of next-token distribution versus temperature on a fixed prompt set.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Batching](../../concepts/cards/batching.md)
- [Kv Cache](../../concepts/cards/kv-cache.md)
- [Logits](../../concepts/cards/logits.md)
- [Sampling](../../concepts/cards/sampling.md)

## Related chapters

- [05 Inference And Sampling](../../books/04-transformers-and-foundation-models/05-inference-and-sampling.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
