# Multilingual Models

## Core explanation

Multilingual models share parameters across languages, enabling cross-lingual retrieval and generation. Performance varies by language pair and training data balance.

## Example

A Spanish employee query can retrieve English policy text if the embedding space aligns concepts.

## Check your understanding

Evaluate recall@5 separately per language on parallel query sets.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Embedding Evaluation](../../concepts/cards/embedding-evaluation.md)
- [Hard Negatives](../../concepts/cards/hard-negatives.md)
- [Re Indexing](../../concepts/cards/re-indexing.md)
- [Vector Governance](../../concepts/cards/vector-governance.md)

## Related chapters

- [06 Embedding Systems In Production](../../books/03-language-and-representation/06-embedding-systems-in-production.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
