# Vector Governance

## Core explanation

Vector governance covers access control, versioning, retention, and audit for embedding stores and indexes. Vectors can leak semantic content of restricted documents if misconfigured.

## Example

Tenant-isolated namespaces prevent one customer's embeddings appearing in another's search results.

## Check your understanding

Attempt cross-tenant retrieval in tests and verify zero unauthorized hits.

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
- [Re Indexing](../../concepts/cards/re-indexing.md)

## Related chapters

- [06 Embedding Systems In Production](../../books/03-language-and-representation/06-embedding-systems-in-production.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
