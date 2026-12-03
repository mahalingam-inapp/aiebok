# Normalization

## Core explanation

Text normalization lowercases, strips diacritics, standardizes whitespace, and canonicalizes equivalents before indexing or tokenization. Over-normalization destroys discriminative identifiers.

## Example

Collapsing hyphens in SKUs merges distinct product codes; preserving case matters for camelCase APIs.

## Check your understanding

Compare retrieval recall with and without aggressive normalization on identifier-heavy queries.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Corpora](../../concepts/cards/corpora.md)
- [Data Provenance](../../concepts/cards/data-provenance.md)
- [Segmentation](../../concepts/cards/segmentation.md)
- [Unicode](../../concepts/cards/unicode.md)

## Related chapters

- [02 Corpora And Text Pipelines](../../books/03-language-and-representation/02-corpora-and-text-pipelines.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
