# 3.5 — Similarity and Vector Search

<p class="study-position" data-course="03-language-and-representation" data-lecture="05-similarity-and-vector-search.md">Search and indexing · Lecture 5 of 6</p>

[← From Sparse Features to Embeddings](04-from-sparse-features-to-embeddings.md) · [Course outline](index.md#course-outline){ .study-overview } · [Embedding Systems in Production →](06-embedding-systems-in-production.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Language and corpus preparation**

    - [Why Language Is Hard](01-why-language-is-hard.md)
    - [Corpora and Text Pipelines](02-corpora-and-text-pipelines.md)

    **Tokens and representations**

    - [Tokenization](03-tokenization.md)
    - [From Sparse Features to Embeddings](04-from-sparse-features-to-embeddings.md)

    **Search and indexing**

    - **Similarity and Vector Search** (current)
    - [Embedding Systems in Production](06-embedding-systems-in-production.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/03-language-and-representation.ipynb){ download } · Use the exercise under **Lecture 05**.

## Before you begin

- Courses 01–02 or equivalent experience
- Vectors and dot products
- Basic text processing

## Why this chapter exists

Connect distance metrics, normalization, nearest neighbors, approximate indexes, clustering, filtering, and ranking.

## Neighbors need a relevance test

‘Borrow a tablet’ and ‘borrow a laptop’ are close in an embedding model. The tablet policy has an age restriction the laptop policy does not.

Similarity proposes candidates. It does not establish which record is legally or operationally applicable. Compare nearest neighbors against metadata-filtered results using actual patron tasks.

!!! note "Enduring principle"
    Retrieval quality depends on representation, metric, index, filters, and query—not the database brand.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Query vector</li><li>Compare against indexed vectors</li><li>Retrieve top k</li><li>Measure recall</li></ol>

## Core concepts

### Dot Product

Dot product measures alignment between vectors—used in attention scores and similarity when magnitudes carry signal. Scale affects ranking unless normalized. See the [Dot Product concept card](../../concepts/cards/dot-product.md).

**Example:** Unnormalized dot products favor longer document embeddings; cosine similarity removes length bias.

**Evidence of understanding:** Compare ranking order for ten queries using dot product versus cosine on the same vectors.

### Cosine Similarity

Cosine similarity measures the angle between vectors, ignoring magnitude—standard for normalized embeddings in retrieval. See the [Cosine Similarity concept card](../../concepts/cards/cosine-similarity.md).

**Example:** Two policy summaries of different lengths can match semantically when cosine is high despite different norms.

**Evidence of understanding:** Verify identical rankings after L2-normalizing embeddings versus raw cosine computation.

### Nearest Neighbors

Nearest-neighbor search returns the closest vectors to a query by a chosen metric. Exact search is fine for small indexes; production scales require approximate methods. See the [Nearest Neighbors concept card](../../concepts/cards/nearest-neighbors.md).

**Example:** Brute-force cosine over 10k chunks is fast; at 10M you need ANN indexes with recall trade-offs.

**Evidence of understanding:** Measure recall@10 of ANN versus exact search on a held-out query set.

### Ann Indexes

Approximate nearest neighbor indexes—HNSW, IVF, LSH—trade recall for speed at million-plus scale. Index parameters must be tuned on representative queries. See the [Ann Indexes concept card](../../concepts/cards/ann-indexes.md).

**Example:** HNSW with efSearch=100 may hit 98% recall@10 at 5ms versus 50ms exact on 1M vectors.

**Evidence of understanding:** Plot latency versus recall@k for three index configurations on production query sample.

### Metadata Filtering

Metadata filtering restricts vector or lexical search by tenant, date, permission, or document type before or after similarity scoring. It enforces policy and improves precision. See the [Metadata Filtering concept card](../../concepts/cards/metadata-filtering.md).

**Example:** Searching only documents where tenant_id matches and effective_date ≤ today prevents cross-customer leakage.

**Evidence of understanding:** Run ten queries with filters and confirm zero results violate authorization metadata.

## Worked example

**Situation:** Hybrid search must return the right policy when some queries are keyword-heavy ("form 1040") and others are conceptual ("can managers deny leave?").

**Baseline:** Single dense retriever only—misses exact form numbers.

**Application:** Run cosine similarity lab, add metadata filters (department, effective date), implement reciprocal rank fusion between BM25 and dense rankings, measure recall@10.

**Test cases:** (1) Normal: paraphrase query. (2) Boundary: filter excludes superseded policy version. (3) Adversarial: query embedding dominated by generic HR words.

**Measurement:** Recall@k per query class (lexical vs semantic), p95 latency with ANN index vs brute force.

**Design question:** Which failure mode justifies adding metadata filters before upgrading the embedding model?

## Follow the code

Run the Python example and compare its output with your prediction.

```python
def cosine(a, b):
    dot = sum(x*y for x, y in zip(a, b))
    na = sum(x*x for x in a) ** 0.5
    nb = sum(y*y for y in b) ** 0.5
    return dot / (na * nb + 1e-9)
q = [0.2, 0.9, 0.1]
docs = {"leave": [0.3, 0.8, 0.0], "expense": [0.9, 0.1, 0.2]}
ranked = sorted(((k, cosine(q, v)) for k, v in docs.items()), key=lambda x: -x[1])
print("dense ranking:", ranked)
```

## Engineering practice

Run the dense ranking. Add a highly similar candidate from the wrong team and write a test that excludes it before choosing the top allowed result.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/03-language-and-representation.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 3.5](../../labs/0305-similarity-and-vector-search.md) for the local commands and test scaffold.

## Knowledge check

1. The dense example puts leave ahead of expense. Does that establish the leave record is authorized?
2. Where would you enforce an explicit department restriction?
3. What comparison would isolate an approximate index's missed neighbors?

??? question "Answer guidance"
    1. No. The example ranks vectors by similarity.
    2. Apply the restriction at the retrieval boundary and confirm restricted content cannot reach generation.
    3. Compare approximate results with exact nearest neighbors using the same vectors, metric, and allowed corpus.

## Failure clinic

**Diagnosis exercise:** Where would you enforce an explicit department restriction?

??? question "Diagnosis guidance"
    Apply the restriction at the retrieval boundary and confirm restricted content cannot reach generation.

## Evidence and further study

- Manning, Raghavan & Schütze — Introduction to Information Retrieval
- Mikolov et al. — Efficient Estimation of Word Representations in Vector Space

## Continue

[← From Sparse Features to Embeddings](04-from-sparse-features-to-embeddings.md) · [Course outline](index.md#course-outline){ .study-overview } · [Embedding Systems in Production →](06-embedding-systems-in-production.md)
{: .study-directions .study-directions--footer }
