# Graph Rag

## Core explanation

Graph RAG combines knowledge graphs with retrieval so multi-hop relations traverse explicit edges. It helps when answers require chained entity relationships.

## Example

'Which vendor supplies part X used in product Y?' may need graph traversal, not one vector search.

## Check your understanding

Compare multi-hop question accuracy versus flat chunk retrieval on ten linked-entity queries.

## When to use

Use when answers must cite private or changing documents, identifiers and paraphrases both appear in queries, or model parametric knowledge is insufficient.

## Limits

Skip when a deterministic query, small fixed FAQ, or fine-tuned behavior already meets requirements with lower ops cost.

## Common failure modes

- Recall failure on acronym-heavy or multi-hop questions
- Stale index after document or embedding model change
- Cross-tenant leakage when metadata filters are missing


## Related concepts

- [Adaptive Rag](../../concepts/cards/adaptive-rag.md)
- [Authorization](../../concepts/cards/authorization.md)
- [Freshness](../../concepts/cards/freshness.md)
- [Multi Hop Retrieval](../../concepts/cards/multi-hop-retrieval.md)

## Related chapters

- [06 Advanced And Enterprise Rag](../../books/06-knowledge-and-retrieval-systems/06-advanced-and-enterprise-rag.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
