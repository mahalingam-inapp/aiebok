# Rnns

## Core explanation

Recurrent neural networks process sequences step by step, maintaining hidden state across time. Serial computation limits parallel training and long-range credit assignment.

## Example

Character-level RNN language models learn spelling but struggle with paragraph-level coherence.

## Check your understanding

Measure training steps/sec versus transformer on the same sequence length.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Bottlenecks](../../concepts/cards/bottlenecks.md)
- [Lstms](../../concepts/cards/lstms.md)
- [N Grams](../../concepts/cards/n-grams.md)
- [Seq2seq](../../concepts/cards/seq2seq.md)

## Related chapters

- [01 Sequence Models Before Transformers](../../books/04-transformers-and-foundation-models/01-sequence-models-before-transformers.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
