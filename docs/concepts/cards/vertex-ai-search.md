# Vertex Ai Search

## Core explanation

Vertex AI Search (Discovery Engine) provides enterprise search and grounding APIs with document ingest and ranking.

## Example

Ingest GCS policy PDFs; grounding API returns answers with source references.

## Check your understanding

Measure grounding citation accuracy versus self-built OpenSearch RAG baseline.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Cloud Iam](../../concepts/cards/cloud-iam.md)
- [Cloud Run And Gke](../../concepts/cards/cloud-run-and-gke.md)
- [Portable Interfaces](../../concepts/cards/portable-interfaces.md)
- [Vertex Ai](../../concepts/cards/vertex-ai.md)

## Related chapters

- [05 Google Cloud And Portable Patterns](../../books/12-cloud-and-enterprise-ai-architecture/05-google-cloud-and-portable-patterns.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
