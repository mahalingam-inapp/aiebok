# Vector Databases

## Capability

Approximate nearest-neighbor search at scale with metadata filtering.

## When to use

Use when dense retrieval must serve millions+ vectors with ACL filters.

## Provider mapping

| Provider | Typical services |
|---|---|
| AWS | OpenSearch k-NN, Aurora pgvector, Bedrock Knowledge Bases |
| Azure | Azure AI Search vector fields, Cosmos DB vector |
| Google Cloud | Vertex AI Vector Search, AlloyDB pgvector |

## What to test

Choose one permitted and one restricted nearest neighbor. Compare approximate results with exact ranking, and verify restricted content never reaches the caller.

## Common pitfalls

Recall/latency trade-offs and reindex cost during embedding model upgrades.

## Related study

- [Cloud capability map](../index.md)
- [Enterprise AI building blocks](../../books/12-cloud-and-enterprise-ai-architecture/01-enterprise-ai-building-blocks.md)
- [Identity and trust boundaries](../../books/12-cloud-and-enterprise-ai-architecture/02-identity-data-and-trust-boundaries.md)
