# Embedding APIs

## Capability

Batch or online text embedding for retrieval, clustering, and classification.

## When to use

Use when retrieval quality depends on a maintained embedding model lifecycle.

## Provider mapping

| Provider | Typical services |
|---|---|
| AWS | Bedrock Titan Embeddings, SageMaker endpoints |
| Azure | Azure OpenAI embeddings, Azure AI Foundry |
| Google Cloud | Vertex text embedding models |

## What to test

Encode the same marked records with the old and new versions. Compare the expected source ranks and rebuild a compatible index before switching the query encoder.

## Common pitfalls

Dimension/version mismatches between index and query break retrieval silently.

## Related study

- [Cloud capability map](../index.md)
- [Enterprise AI building blocks](../../books/12-cloud-and-enterprise-ai-architecture/01-enterprise-ai-building-blocks.md)
- [Identity and trust boundaries](../../books/12-cloud-and-enterprise-ai-architecture/02-identity-data-and-trust-boundaries.md)
