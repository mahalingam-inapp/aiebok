# Bottlenecks

## Core explanation

Information bottlenecks force compressive representations—fixed-size context vectors or limited bandwidth channels. They create trade-offs between memory and expressiveness.

## Example

Early seq2seq used a single context vector for entire sentences, losing detail on long inputs.

## Check your understanding

Compare output quality on 50-token versus 500-token inputs through a fixed bottleneck.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Lstms](../../concepts/cards/lstms.md)
- [N Grams](../../concepts/cards/n-grams.md)
- [Rnns](../../concepts/cards/rnns.md)
- [Seq2seq](../../concepts/cards/seq2seq.md)

## Related chapters

- [01 Sequence Models Before Transformers](../../books/04-transformers-and-foundation-models/01-sequence-models-before-transformers.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
