# Document Ingestion Pipelines

## Capability

Parse, chunk, enrich, and index documents with provenance.

## When to use

Use when source formats vary (PDF, HTML, tickets) and lineage matters.

## Provider mapping

| Provider | Typical services |
|---|---|
| AWS | Textract + Lambda + Step Functions, Bedrock KB ingestion |
| Azure | Document Intelligence + Azure Functions + AI Search indexers |
| Google Cloud | Document AI + Cloud Functions + Vertex Search importers |

## What to test

Use two versions of a policy table. Check that each chunk retains the correct version, page or row, and effective permissions.

## Common pitfalls

OCR errors and chunk-boundary mistakes propagate into RAG answers.

## Related study

- [Cloud capability map](../index.md)
- [Enterprise AI building blocks](../../books/12-cloud-and-enterprise-ai-architecture/01-enterprise-ai-building-blocks.md)
- [Identity and trust boundaries](../../books/12-cloud-and-enterprise-ai-architecture/02-identity-data-and-trust-boundaries.md)
