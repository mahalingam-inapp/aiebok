# Shared Retrieval

## Core explanation

Shared retrieval services provide governed indexes, embedding pipelines, and search APIs reused across products.

## Example

Enterprise policy index serves HR bot and IT bot with tenant filters from one platform team.

## Check your understanding

Measure index freshness SLA and per-tenant isolation in platform tests.

## When to use

Use when answers must cite private or changing documents, identifiers and paraphrases both appear in queries, or model parametric knowledge is insufficient.

## Limits

Skip when a deterministic query, small fixed FAQ, or fine-tuned behavior already meets requirements with lower ops cost.

## Common failure modes

- Recall failure on acronym-heavy or multi-hop questions
- Stale index after document or embedding model change
- Cross-tenant leakage when metadata filters are missing


## Related concepts

- [Ai Gateways](../../concepts/cards/ai-gateways.md)
- [Model Catalog](../../concepts/cards/model-catalog.md)
- [Platform Engineering](../../concepts/cards/platform-engineering.md)
- [Tool Registry](../../concepts/cards/tool-registry.md)

## Related chapters

- [01 Enterprise Ai Building Blocks](../../books/12-cloud-and-enterprise-ai-architecture/01-enterprise-ai-building-blocks.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
