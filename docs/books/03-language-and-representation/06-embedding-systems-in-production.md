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

## Learning objectives

- Explain why embedding systems in production matters using the chapter scenario, not abstract definitions alone.
- Trace how **embedding evaluation** and **multilingual models** interact in the book-level visual.
- Implement or design the bounded practice while holding evaluation cases fixed.
- Diagnose at least two failure modes specific to vector governance.
- Decide where this chapter's mechanism belongs in a production architecture and what evidence justifies it.

!!! note "Enduring principle"
    Embedding changes are data migrations with quality, compatibility, and operational consequences.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Versioned embedding model</li><li>Encode documents and queries consistently</li><li>Switch indexes after validation</li></ol>

## Core concepts

The concepts form a system, not a vocabulary list. Read each section below before attempting the practice exercise.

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

**Book scenario:** Employees search for policies using vocabulary different from the source documents.

**Situation:** The company swaps embedding models quarterly; after re-indexing, previously correct answers disappear for French and Portuguese policies.

**Baseline:** Silent model swap with no eval regression gate.

**Application:** Build retrieval eval with realistic queries, hard negatives, multilingual slice; version embedding model in registry; plan re-index with shadow traffic and tenant-scoped indexes.

**Test cases:** (1) Normal: English policy query post-upgrade. (2) Boundary: cross-lingual query (Spanish query, English doc). (3) Adversarial: tenant A index accidentally includes tenant B vectors.

**Measurement:** NDCG@10 by language slice before/after re-index; time-to-rollback; hard-negative false-positive rate.

**Design question:** What contract must the embedding service expose so product teams treat upgrades as data migrations?

## Follow the code

Run this short Python demonstration of **embedding systems in production**. Identify the input, the decision or calculation, and the printed result.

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

Predict the result before you run it. Change one input, then explain the resulting difference using the mechanism from the worked example.

For a longer implementation, run the [course code sample](../../code-samples/03-tokenization-vectors.py). The outage document should rank highest because it shares the query's weighted terms; the example also exposes the limits of lexical features.

## Engineering practice

**Build:** Create a retrieval evaluation set with realistic queries and hard negatives.

Work in three passes tailored to this chapter:

1. **Baseline:** Implement the task without embedding evaluation and record quality, latency, and failure cases.
2. **Mechanism:** Add multilingual models while keeping inputs and evaluation fixed; note what changed in intermediate state.
3. **Judgment:** Compare outcomes on normal, boundary, and adversarial cases; document when embedding systems in production earns its operational cost.

Capture assumptions, test cases, results, and one architecture decision record. A successful lab explains *why* behavior changed, not merely that the program ran.

**Section checkpoint**

Record the top document for a token-overlap query and a synonym-only query. Explain the difference.

Compare your prediction with the chapter demonstration and explain which input changed the result. The [course notebook](../../assets/notebooks/03-language-and-representation.ipynb){ download } contains the runnable examples and a checked experiment. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

## Spec-driven habit

Every chapter lab pairs reading with **executable acceptance**. Before implementing book 3.6 — embedding systems in production:

1. Draft cases in `test_lab.py` or `specs/lab-0306.yaml`.
2. Use [Cursor Plan/Agent](https://cursor.com/) with "read spec first, then minimal diff".
3. Or use [OpenSpec](https://openspec.dev/) `/opsx:propose` so requirements live in `openspec/` next to code.

→ [Spec-driven workflow guide](../../getting-started/spec-driven-workflow.md) · [Lab 3.6](../../labs/0306-embedding-systems-in-production.md)


## Architecture lens

For a production design in **Language and Representation**, make the following explicit for **embedding systems in production**:

| Concern | Question to answer |
|---|---|
| **Ownership** | Which service owns embedding evaluation versus downstream consumers of its output? |
| **Contract** | What typed inputs, outputs, errors, and version does the hard negatives boundary expose? |
| **Evidence** | Which eval slices prove embedding systems in production meets requirements before and after each release? |
| **Security** | What untrusted data crosses the vector governance boundary and how is it sanitized or authorized? |
| **Operations** | What is logged at this chapter's transition, what triggers retry or rollback, and what is cached? |
| **Economics** | Which resource—tokens, retrieval calls, GPU seconds, human review—dominates cost for this mechanism? |

## Failure clinic

**Diagnosis exercise:** How do hard negatives reveal regressions average metrics hide?

??? question "Diagnosis guidance"
    Top doc is plausible but wrong; average NDCG stays flat.

Reproduce failures at the chapter boundary—do not debug only final output.

| Failure | Symptom | Likely cause | First response |
|---|---|---|---|
| **Baseline illusion** | The system looks fine on demo prompts but fails on the book scenario | Evaluation cases do not cover embedding evaluation or multilingual models | Add the chapter's normal, boundary, and adversarial cases before tuning |
| **Mechanism mismatch** | Adding complexity does not improve the measured outcome | embedding systems in production is applied at the wrong layer or without fixing inputs | Trace the lecture’s mechanism diagram and verify the transition this chapter owns |
| **Silent degradation** | Outputs remain fluent while decisions become wrong | Failure in vector governance without observability at that boundary | Log intermediate state, version config, and compare against the baseline |
| **Operational drift** | Quality changes after deploy though prompts are unchanged | Data, permissions, or upstream embedding evaluation behavior shifted | Pin versions, inspect ingestion and policy filters, re-run slice evals |

Select and evaluate embedding models, manage versions and re-indexing, protect tenant boundaries, and monitor drift. When triaging, preserve authorized, minimized evidence and the model or index version. Keep raw content inside its approved access and retention policy.

## Evolution lens

- **Yesterday:** Manual playbooks, brittle rules, or single-pass models handled parts of embedding systems in production without explicit embedding evaluation.
- **Today:** Engineering teams implement embedding systems in production as testable components with baselines, typed boundaries, and stage-specific evaluation.
- **Tomorrow:** Better automation may reduce toil, but vector governance and governance constraints will still require explicit design.
- **What survives:** Embedding changes are data migrations with quality, compatibility, and operational consequences.

## Knowledge check

1. Why are embedding changes data migrations rather than config tweaks?
2. How do hard negatives reveal regressions average metrics hide?
3. What baseline skips re-index evaluation?

??? question "Answer guidance"
    Q1: Vector space geometry changes—indexes must rebuild and compat breaks. Q2: Top doc is plausible but wrong; average NDCG stays flat. Q3: Deploy new model without shadow eval on multilingual slice.

## Mastery questions

??? tip "Model answers (proficient level)"
        1. **Explain embedding evaluation without jargon and give a counterexample.**
       *Proficient answer:* embedding evaluation measures retrieval quality—recall, mrr, ndcg—on realistic queries with hard negatives. Counterexample: applying it when the task is fully deterministic and cheaper to hard-code.
    2. **Compare multilingual models with vector governance using quality, cost, latency, and risk.**
       *Proficient answer:* multilingual models share parameters across languages, enabling cross-lingual retrieval and generation; vector governance covers access control, versioning, retention, and audit for embedding stores and indexes. Trade quality gains against operational and security cost on the chapter scenario.
    3. **Design a minimal experiment that tests the chapter's central claim.**
       *Proficient answer:* Fix a baseline and three cases (normal, boundary, adversarial). Add only the chapter mechanism, measure one task metric plus cost/latency, and pre-register what result would falsify the claim.
    4. **Identify which component should own validation, authorization, and observability.**
       *Proficient answer:* Validation belongs at the typed boundary after multilingual models; authorization before any side effect or retrieval of restricted data; observability at the transition embedding systems in production introduces in the mechanism diagram.
    5. **State what would remain true if today's leading libraries and vendors disappeared.**
       *Proficient answer:* Embedding changes are data migrations with quality, compatibility, and operational consequences.

## Self-assessment rubric

| Level | Evidence |
|---|---|
| Not yet | Can repeat terms but cannot trace the visual or predict the sample. |
| Developing | Can explain the mechanism and complete the normal case with help. |
| Proficient | Can implement the exercise, diagnose a failure, and compare a baseline. |
| Transfer | Can defend an architecture choice in a new domain with evaluation evidence. |

## Evidence and further study

- Manning, Raghavan & Schütze — Introduction to Information Retrieval
- Mikolov et al. — Efficient Estimation of Word Representations in Vector Space

## Continue

[← Similarity and Vector Search](05-similarity-and-vector-search.md) · [Course outline](index.md#course-outline){ .study-overview } · [Course project →](index.md#course-project)
{: .study-directions .study-directions--footer }
