# Re Indexing

## Core explanation

Re-indexing rebuilds search indexes after embedding model or chunking changes. It is a data migration with downtime, cost, and quality validation requirements.

## Example

Switching embedding models requires dual-running indexes until recall parity is proven.

## Check your understanding

Compare recall@10 old versus new index on the same eval set before cutover.

## When to use

Use when answers must cite private or changing documents, identifiers and paraphrases both appear in queries, or model parametric knowledge is insufficient.

## Limits

Skip when a deterministic query, small fixed FAQ, or fine-tuned behavior already meets requirements with lower ops cost.

## Common failure modes

- Recall failure on acronym-heavy or multi-hop questions
- Stale index after document or embedding model change
- Cross-tenant leakage when metadata filters are missing


## Related concepts

- [Embedding Evaluation](../../concepts/cards/embedding-evaluation.md)
- [Hard Negatives](../../concepts/cards/hard-negatives.md)
- [Multilingual Models](../../concepts/cards/multilingual-models.md)
- [Vector Governance](../../concepts/cards/vector-governance.md)

## Related chapters

- [06 Embedding Systems In Production](../../books/03-language-and-representation/06-embedding-systems-in-production.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
