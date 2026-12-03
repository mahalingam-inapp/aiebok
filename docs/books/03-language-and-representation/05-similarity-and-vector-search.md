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

**Situation:** A staff query matches leave and expense policies. A payroll-only vector is an exact semantic match for the query.

**Baseline:** Use cosine to rank every vector in storage.

**Application:** Filter records using caller scope and skip undefined similarities before sorting. Leave is the first eligible result for staff.

**Test cases:** Compare staff, payroll, and a caller with no authorized records. Include a stored zero vector.

**Measurement:** Inspect returned IDs as well as scores. The payroll record must never appear in a staff result, even though it has the largest unfiltered score.

**Design question:** How would you separate misses due to the index from exclusions due to the access policy?

## Worked walkthrough

### Separate what is similar from what is permitted

The numerical example ranks the leave record ahead of the expense record by cosine. If a third record has the same direction as the query but is restricted to payroll, it would be the closest by that metric. The caller still cannot receive it. Retrieve against the permitted corpus or use an index with an access filter that is enforced before returning evidence.

Cosine divides the dot product by both lengths. Two vectors with the same direction have cosine one even if one is twice as long. Use the same encoder, normalization and metric on the query and stored records. Decide explicitly what happens with a zero vector. An index optimized for a different metric can give unexpected rankings even when the code accepts the input.

Once exact search works on a small allowed collection, compare an approximate index to it. Use the same query vectors and labels. Record which exact neighbors are recovered and how much latency changes, especially under restrictive filters. Changing the encoder and the index together makes the cause of a ranking difference harder to isolate.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
from math import hypot

def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b, strict=True))
    lengths = hypot(*a) * hypot(*b)
    return dot / lengths if lengths else None

def rank(query, records, team):
    scored = []
    for source, (vector, audience) in records.items():
        if team in audience and (score := cosine(query, vector)) is not None:
            scored.append((source, score))
    return sorted(scored, key=lambda row: (-row[1], row[0]))

query = (0.2, 0.9, 0.1)
records = {
    "leave": ((0.3, 0.8, 0.0), {"staff"}),
    "expense": ((0.9, 0.1, 0.2), {"staff"}),
    "payroll": (query, {"payroll"}),
    "empty": ((0, 0, 0), {"staff"}),
}
assert cosine(query, (0, 0, 0)) is None
assert [source for source, _ in rank(query, records, "staff")] == ["leave", "expense"]
assert rank(query, records, "payroll")[0][0] == "payroll"
print("Staff ranking:", rank(query, records, "staff"))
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
