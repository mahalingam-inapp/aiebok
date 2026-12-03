# 3.6 — Embedding Systems in Production

<p class="study-position" data-course="03-language-and-representation" data-lecture="06-embedding-systems-in-production.md">Search and indexing · Lecture 6 of 6</p>

[← Similarity and Vector Search](05-similarity-and-vector-search.md) · [Course outline](index.md#course-outline){ .study-overview } · [Course project →](index.md#course-project)
{: .study-directions }

??? note "Jump to a lecture"

    **Language and corpus preparation**

    - [Why Language Is Hard](01-why-language-is-hard.md)
    - [Corpora and Text Pipelines](02-corpora-and-text-pipelines.md)

    **Tokens and representations**

    - [Tokenization](03-tokenization.md)
    - [From Sparse Features to Embeddings](04-from-sparse-features-to-embeddings.md)

    **Search and indexing**

    - [Similarity and Vector Search](05-similarity-and-vector-search.md)
    - **Embedding Systems in Production** (current)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/03-language-and-representation.ipynb){ download } · Use the exercise under **Lecture 06**.

## Before you begin

- Courses 01–02 or equivalent experience
- Vectors and dot products
- Basic text processing

## Why this chapter exists

Select and evaluate embedding models, manage versions and re-indexing, protect tenant boundaries, and monitor drift.

## An embedding upgrade has a migration window

Marisol switches a new model on for query encoding while overnight indexing still uses the old version. Individual requests complete, but useful results disappear for half the languages.

Version query and document vectors together. Build and test a second index before moving traffic. Keep a small per-language query set so the rollback decision does not depend on broad engagement changes.

!!! note "Enduring principle"
    Embedding changes are data migrations with quality, compatibility, and operational consequences.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Versioned embedding model</li><li>Encode documents and queries consistently</li><li>Switch indexes after validation</li></ol>

## Core concepts

### Embedding Evaluation

Embedding evaluation measures retrieval quality—recall, MRR, nDCG—on realistic queries with hard negatives. Benchmarks must mirror production language and domains. See the [Embedding Evaluation concept card](../../concepts/cards/embedding-evaluation.md).

**Example:** Evaluating only easy paraphrases overstates performance versus queries with acronyms and typos.

**Evidence of understanding:** Build 50 queries with annotated gold passages and hard negatives; report recall@5 and MRR.

### Multilingual Models

Multilingual models share parameters across languages, enabling cross-lingual retrieval and generation. Performance varies by language pair and training data balance. See the [Multilingual Models concept card](../../concepts/cards/multilingual-models.md).

**Example:** A Spanish employee query can retrieve English policy text if the embedding space aligns concepts.

**Evidence of understanding:** Evaluate recall@5 separately per language on parallel query sets.

### Hard Negatives

Hard negatives are plausible but incorrect passages that confuse retrievers—essential for training and evaluation realism. Easy negatives inflate metrics. See the [Hard Negatives concept card](../../concepts/cards/hard-negatives.md).

**Example:** A chunk about vacation policy is a hard negative for a sick-leave query sharing HR vocabulary.

**Evidence of understanding:** Include at least three hard negatives per query in eval sets and report recall drop versus easy-only sets.

### Re-Indexing

Re-indexing rebuilds search indexes after embedding model or chunking changes. It is a data migration with downtime, cost, and quality validation requirements. See the [Re-Indexing concept card](../../concepts/cards/re-indexing.md).

**Example:** Switching embedding models requires dual-running indexes until recall parity is proven.

**Evidence of understanding:** Compare recall@10 old versus new index on the same eval set before cutover.

### Vector Governance

Vector governance covers access control, versioning, retention, and audit for embedding stores and indexes. Vectors can leak semantic content of restricted documents if misconfigured. See the [Vector Governance concept card](../../concepts/cards/vector-governance.md).

**Example:** Tenant-isolated namespaces prevent one customer's embeddings appearing in another's search results.

**Evidence of understanding:** Attempt cross-tenant retrieval in tests and verify zero unauthorized hits.

## Worked example

**Situation:** The company swaps embedding models quarterly; after re-indexing, previously correct answers disappear for French and Portuguese policies.

**Baseline:** Silent model swap with no eval regression gate.

**Application:** Build retrieval eval with realistic queries, hard negatives, multilingual slice; version embedding model in registry; plan re-index with shadow traffic and tenant-scoped indexes.

**Test cases:** (1) Normal: English policy query post-upgrade. (2) Boundary: cross-lingual query (Spanish query, English doc). (3) Adversarial: tenant A index accidentally includes tenant B vectors.

**Measurement:** NDCG@10 by language slice before/after re-index; time-to-rollback; hard-negative false-positive rate.

**Design question:** What contract must the embedding service expose so product teams treat upgrades as data migrations?

## Worked walkthrough

### Roll out a vector change as a data migration

The tiny evaluation has one English and one French case. Version 1 gets the English case right and misses French. Version 2 does the reverse. Both pool to one correct result in two, so an aggregate score would report a tie. Look first at the required language slices and the examples they contain. One case per slice demonstrates the calculation and cannot establish a reliable migration decision.

With version 2, re-encode the documents and the queries together. Equal vector width says nothing about whether coordinate 42 has the same meaning across versions. Version the encoder, preprocessing, index generation, and filter rules as a unit. During a shadow evaluation, keep the old route serving users while the new route records its outcomes.

Build hard negatives that share words or intent with the relevant passage but give an incorrect scope, revision, or answer. Include them before switching. If a required slice regresses, restore the old query encoder and compatible index together before replaying a known query.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
cases = [
    ("en", "leave-en", {"v1": ["leave-en"], "v2": ["expense-en"]}),
    ("fr", "leave-fr", {"v1": ["expense-fr"], "v2": ["leave-fr"]}),
]

for cohort in sorted({row[0] for row in cases}):
    rows = [row for row in cases if row[0] == cohort]
    recall_at_1 = {
        version: sum(ranked[version][:1] == [expected] for _, expected, ranked in rows) / len(rows)
        for version in ("v1", "v2")
    }
    print(cohort, recall_at_1)
```

**Read the result.** Version v1 wins the English case and v2 wins the French case. The tiny fixture shows why the same version must be scored on every cohort and why a one-case result cannot establish production gains.

## Engineering practice

Keep the English and French examples as separate test groups. Add one plausible but wrong answer and compare the two versions on both groups.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/03-language-and-representation.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 3.6](../../labs/0306-embedding-systems-in-production.md) for the local commands and test scaffold.

## Knowledge check

1. Version 1 passes English and fails French. Version 2 reverses those results. Which passes both cohorts?
2. Can queries encoded with version 2 safely use version 1 vectors just because the dimensions match?
3. What must an embedding rollback restore?

??? question "Answer guidance"
    1. Neither. A pooled average hides the language trade-off.
    2. Equal dimensions do not establish that the models use the same vector space.
    3. Restore a compatible query encoder, document index, and retrieval configuration together.

## Failure clinic

**Diagnosis exercise:** Can queries encoded with version 2 safely use version 1 vectors just because the dimensions match?

??? question "Diagnosis guidance"
    Equal dimensions do not establish that the models use the same vector space.

## Evidence and further study

- Manning, Raghavan & Schütze — Introduction to Information Retrieval
- Mikolov et al. — Efficient Estimation of Word Representations in Vector Space

## Continue

[← Similarity and Vector Search](05-similarity-and-vector-search.md) · [Course outline](index.md#course-outline){ .study-overview } · [Course project →](index.md#course-project)
{: .study-directions .study-directions--footer }
