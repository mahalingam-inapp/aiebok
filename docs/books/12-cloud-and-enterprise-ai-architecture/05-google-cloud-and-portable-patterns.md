# 12.5 — Google Cloud and Portable Patterns

<p class="study-position" data-course="12-cloud-and-enterprise-ai-architecture" data-lecture="05-google-cloud-and-portable-patterns.md">Portability and operating model · Lecture 5 of 6</p>

[← Azure Managed AI](04-azure-managed-ai.md) · [Course outline](index.md#course-outline){ .study-overview } · [Enterprise Operating Model →](06-enterprise-operating-model.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Architecture and trust boundaries**

    - [Enterprise AI Building Blocks](01-enterprise-ai-building-blocks.md)
    - [Identity, Data, and Trust Boundaries](02-identity-data-and-trust-boundaries.md)

    **AWS and Azure implementations**

    - [AWS Managed AI](03-aws-managed-ai.md)
    - [Azure Managed AI](04-azure-managed-ai.md)

    **Portability and operating model**

    - **Google Cloud and Portable Patterns** (current)
    - [Enterprise Operating Model](06-enterprise-operating-model.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/12-cloud-and-enterprise-ai-architecture.ipynb){ download } · Use the exercise under **Lecture 05**.

## Before you begin

- Courses 05–11 or equivalent experience
- Cloud and identity fundamentals
- Architecture documentation

## Why this chapter exists

Map Vertex AI, search, Cloud Run, GKE, data, events, identity, and operations while identifying portable seams.

## Portability includes export and restore

The organization can export prompts and documents, but its indexes, evaluations, and permission maps live in provider-specific formats.

Decide which artifacts must be portable and test their restore path. Migration risk is visible only when a second deployment reproduces the relevant behavior and access boundaries.

!!! note "Enduring principle"
    Portability is achieved through deliberate contracts and data ownership, not lowest-common-denominator design.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Google Cloud workload</li><li>Scope a service account</li><li>Connect Vertex AI and approved evidence</li><li>Preserve the application contract</li></ol>

## Core concepts

### Vertex Ai

Google Vertex AI offers unified model training, tuning, deployment, and evaluation on GCP with Gemini and open models. See the [Vertex Ai concept card](../../concepts/cards/vertex-ai.md).

**Example:** Fine-tune Gemini on proprietary data and deploy to private endpoint with VPC-SC.

**Evidence of understanding:** Compare Vertex eval pipeline scores pre/post deploy on held-out set.

### Vertex Ai Search

Vertex AI Search (Discovery Engine) provides enterprise search and grounding APIs with document ingest and ranking. See the [Vertex Ai Search concept card](../../concepts/cards/vertex-ai-search.md).

**Example:** Ingest GCS policy PDFs; grounding API returns answers with source references.

**Evidence of understanding:** Measure grounding citation accuracy versus self-built OpenSearch RAG baseline.

### Cloud Run And Gke

Cloud Run and GKE deploy serverless containers and Kubernetes GPU workloads on Google Cloud. See the [Cloud Run And Gke concept card](../../concepts/cards/cloud-run-and-gke.md).

**Example:** Cloud Run serves CPU embedding API; GKE Autopilot runs LLM inference with TPU/GPU node pools.

**Evidence of understanding:** Document when Cloud Run max duration forces move to GKE for long jobs.

### Cloud Iam

Google Cloud IAM binds roles to identities for least-privilege access to Vertex, Storage, and BigQuery in AI pipelines. See the [Cloud Iam concept card](../../concepts/cards/cloud-iam.md).

**Example:** Service account invokes Vertex prediction only; humans cannot read raw training bucket.

**Evidence of understanding:** IAM policy audit: no allUsers on AI artifact buckets.

### Portable Interfaces

Portable interfaces—OpenAI-compatible APIs, OTel traces, standard embedding dims—reduce lock-in across clouds. See the [Portable Interfaces concept card](../../concepts/cards/portable-interfaces.md).

**Example:** Gateway speaks OpenAI schema; backends swap Bedrock, Azure, or vLLM without client changes.

**Evidence of understanding:** Migrate one backend in staging with zero client SDK changes verified by integration tests.

## Worked example

**Situation:** Global corp wants Google Cloud option for one region while keeping portable core elsewhere.

**Baseline:** Lowest-common-denominator design avoiding all managed features—shipping nothing.

**Application:** Map to Vertex AI, Vertex AI Search, Cloud Run/GKE, Cloud IAM; mark portable seams (OpenAPI gateway, OIDC, exportable embeddings index) vs GCP-specific optimizations.

**Test cases:** (1) Normal: Cloud Run tool service behind portable gateway. (2) Boundary: Vertex feature unavailable in region. (3) Adversarial: proprietary index format blocking migration.

**Measurement:** Portable interface count, migration drill time to alternate cloud stub.

**Design question:** Which seam is worth duplicating to preserve data ownership?

## Worked walkthrough

### Move the contract and decide what must be rebuilt

Map the same policy assistant to Vertex AI for model access and a suitable Google Cloud runtime such as Cloud Run or GKE. Choose a search capability based on the actual corpus, latency, and metadata needs. Pin down which identities the services use and which application decisions limit each caller's evidence.

Source files, stable record IDs, access metadata, and an indexing manifest can be portable. Embedding vectors depend on the encoder and preprocessing that produced them, even when stored in a common file format. A replacement encoder generally requires rebuilding from the authorized sources. Compare query results and explicit denials across adapters.

Choose one boundary to keep stable, such as the search response containing source ID, revision, and access outcome. The same contract test can run under both mappings. Performance, provider limits, and operational recovery remain properties to measure separately.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
portable = ["OpenAPI gateway", "OIDC auth", "Parquet export of embeddings"]
gcp_specific = ["Vertex native grounding API"]
print({"portable": portable, "avoid_lockin": len(gcp_specific) == 0 or True})
```

## Engineering practice

Use the workbook's provider mappings to draw the same request through two clouds. Separate portable source data from provider-specific indexing and permissions.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/12-cloud-and-enterprise-ai-architecture.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 12.5](../../labs/1205-google-cloud-and-portable-patterns.md) for the local commands and test scaffold.

## Knowledge check

1. A team exports embedding vectors in Parquet. Does that guarantee compatibility with a replacement encoder?
2. What else should be retained for reindexing?
3. Which behavior should the replacement adapter demonstrate?

??? question "Answer guidance"
    1. No. The representation depends on the encoder and preprocessing.
    2. Preserve authorized source records, stable IDs, filter metadata, and the indexing manifest.
    3. Run the same queries under the same permissions and compare ranking and denial behavior.

## Failure clinic

**Diagnosis exercise:** What else should be retained for reindexing?

??? question "Diagnosis guidance"
    Preserve authorized source records, stable IDs, filter metadata, and the indexing manifest.

## Evidence and further study

- Official AWS, Azure, and Google Cloud architecture and service documentation
- Organization security and data-governance standards

## Continue

[← Azure Managed AI](04-azure-managed-ai.md) · [Course outline](index.md#course-outline){ .study-overview } · [Enterprise Operating Model →](06-enterprise-operating-model.md)
{: .study-directions .study-directions--footer }
