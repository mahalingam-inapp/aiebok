# N Grams

## Core explanation

N-gram models predict tokens from local history of n−1 prior tokens—simple, fast, and limited to short context. They remain baselines for compression and sanity checks.

## Example

A trigram model captures 'New York' but not dependencies spanning whole paragraphs.

## Check your understanding

Compare perplexity of n-gram versus small neural LM on the same held-out corpus.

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
- [Rnns](../../concepts/cards/rnns.md)
- [Seq2seq](../../concepts/cards/seq2seq.md)

## Related chapters

- [01 Sequence Models Before Transformers](../../books/04-transformers-and-foundation-models/01-sequence-models-before-transformers.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
