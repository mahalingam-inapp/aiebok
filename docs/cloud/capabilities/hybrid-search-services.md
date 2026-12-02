# Hybrid Search Services

## Capability

Lexical + semantic ranking in one managed search product.

## When to use

Use for enterprise document search with identifiers and paraphrases.

## Provider mapping

| Provider | Typical services |
|---|---|
| AWS | OpenSearch hybrid queries, Kendra |
| Azure | Azure AI Search semantic ranker + BM25 |
| Google Cloud | Vertex AI Search |

## What to test

Run an exact identifier and a paraphrase against the same corpus. Compare lexical, dense, and combined rankings. Record which revision each result points to.

## Common pitfalls

Semantic ranker latency and tuning complexity vs. self-managed RRF.

## Related study

- [Cloud capability map](../index.md)
- [Enterprise AI building blocks](../../books/12-cloud-and-enterprise-ai-architecture/01-enterprise-ai-building-blocks.md)
- [Identity and trust boundaries](../../books/12-cloud-and-enterprise-ai-architecture/02-identity-data-and-trust-boundaries.md)
