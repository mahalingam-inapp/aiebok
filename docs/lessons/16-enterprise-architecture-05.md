# Google Cloud and Portable Patterns

**Lesson ID:** `16-enterprise-architecture-05`

## Objective

Map Vertex AI, search, Cloud Run, GKE, data, events, identity, and operations while identifying portable seams.

## Read

- Primary: [Google Cloud and Portable Patterns](../books/12-cloud-and-enterprise-ai-architecture/05-google-cloud-and-portable-patterns.md)

## Core concepts

- [Vertex AI](../concepts/cards/vertex-ai.md)
- [Vertex AI Search](../concepts/cards/vertex-ai-search.md)
- [Cloud Run and GKE](../concepts/cards/cloud-run-and-gke.md)

## Exercise

Use the workbook's provider mappings to draw the same request through two clouds. Separate portable source data from provider-specific indexing and permissions.

## Practice

- [Run the matching lab](../labs/1205-google-cloud-and-portable-patterns.md).

## Check yourself

1. A team exports embedding vectors in Parquet. Does that guarantee compatibility with a replacement encoder?
2. What else should be retained for reindexing?
3. Which behavior should the replacement adapter demonstrate?

??? question "Answer guidance"
    1. No. The representation depends on the encoder and preprocessing.
    2. Preserve authorized source records, stable IDs, filter metadata, and the indexing manifest.
    3. Run the same queries under the same permissions and compare ranking and denial behavior.
