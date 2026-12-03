# 6.4 — Ranking and Context Selection

<p class="study-position" data-course="06-knowledge-and-retrieval-systems" data-lecture="04-ranking-and-context-selection.md">Retrieval and reranking · Lecture 4 of 6</p>

[← Retrieval](03-retrieval.md) · [Course outline](index.md#course-outline){ .study-overview } · [RAG Generation and Citations →](05-rag-generation-and-citations.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Knowledge strategy and ingestion**

    - [Knowledge Outside the Model](01-knowledge-outside-the-model.md)
    - [Document Ingestion](02-document-ingestion.md)

    **Retrieval and reranking**

    - [Retrieval](03-retrieval.md)
    - **Ranking and Context Selection** (current)

    **Grounded answers and enterprise constraints**

    - [RAG Generation and Citations](05-rag-generation-and-citations.md)
    - [Advanced and Enterprise RAG](06-advanced-and-enterprise-rag.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/06-knowledge-and-retrieval-systems.ipynb){ download } · Use the exercise under **Lecture 04**.

## Before you begin

- Courses 03–05 or equivalent experience
- Embeddings and search
- Structured model output

## Why this chapter exists

Use fusion, reranking, diversity, deduplication, compression, and token-aware packing.

## Reranking must keep the date attached

The current policy ranks first for relevance, but the employee’s purchase predates it. The reranker rewards text similarity and ignores effective dates.

Enforce eligibility before comparing relevance. Keep temporal and access checks as auditable filters, then compare rank quality only among eligible passages. This makes it easier to distinguish a missing candidate from a scoring error.

!!! note "Enduring principle"
    Every selected passage competes for limited attention; more context can reduce quality.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Several candidate lists</li><li>Fuse and rerank</li><li>Pack the strongest complete passages</li></ol>

## Core concepts

### Reciprocal Rank Fusion

Reciprocal rank fusion merges ranked lists by summing 1/(k + rank) per document across retrievers. See the [Reciprocal Rank Fusion concept card](../../concepts/cards/reciprocal-rank-fusion.md).

**Example:** A document ranked third lexically and second densely outscores a single-list winner.

**Evidence of understanding:** Fuse two hand-built rankings and verify the dual-high document gets top fused score.

### Rerankers

Rerankers rescore top-k candidates with cross-attention models more accurate than bi-encoders alone. They add latency proportional to candidates rescored. See the [Rerankers concept card](../../concepts/cards/rerankers.md).

**Example:** Cross-encoder reranking top-50 BM25 hits improves precision@5 for policy QA.

**Evidence of understanding:** Measure nDCG@5 and p95 latency with reranker on versus off at k=50.

### Diversity

Diversity in context selection avoids redundant passages that waste tokens on repeated facts. Maximal marginal relevance is a common heuristic. See the [Diversity concept card](../../concepts/cards/diversity.md).

**Example:** Three chunks saying the same PTO limit add no value; one plus related exceptions is better.

**Evidence of understanding:** Compare unique fact coverage at fixed token budget with and without MMR selection.

### Deduplication

Deduplication removes near-duplicate training examples that inflate metrics and memorization. See the [Deduplication concept card](../../concepts/cards/deduplication.md).

**Example:** Duplicate FAQ pairs in SFT data cause verbatim regurgitation in deployment.

**Evidence of understanding:** Report duplicate rate before/after MinHash dedup on training corpus.

### Context Packing

Context packing fits selected passages into the token window respecting priority, citation needs, and truncation rules. Packing order affects what the model emphasizes. See the [Context Packing concept card](../../concepts/cards/context-packing.md).

**Example:** Place highest-scored evidence first when middle-context attention is weaker in long windows.

**Evidence of understanding:** Compare faithfulness when critical passage is first versus last at equal total tokens.

## Worked example

**Situation:** Initial retrieval returns twenty chunks but the model only accepts four; ranking and packing determine answer quality.

**Baseline:** Take top-4 by BM25 score—redundant sections crowd out diversity.

**Application:** Apply reciprocal rank fusion across retrievers, cross-encoder rerank, MMR diversity, deduplicate near-identical chunks, token-aware packer respecting citation metadata.

**Test cases:** (1) Normal: diverse relevant sections. (2) Boundary: token budget fits exactly three chunks. (3) Adversarial: near-duplicate chunks from template boilerplate flooding top ranks.

**Measurement:** Answer faithfulness vs number of chunks packed; latency added by reranker; redundancy rate in context.

**Design question:** When does adding more retrieved context reduce answer quality?

<figure class="lecture-figure" markdown="1">

![At k = 60, A appears first in list one, C appears second in list two, and B appears in both. B receives 1/62 plus 1/61 and ranks first.](../../assets/illustrations/retrieval-04.png)

<figcaption>At k = 60, A appears first in list one, C appears second in list two, and B appears in both. B receives 1/62 plus 1/61 and ranks first.</figcaption>
</figure>

## Worked walkthrough

### Fuse two rankings by hand

Take ranked lists [A, B] and [B, C] and reciprocal rank fusion with a constant of 60. A contributes 1/61 from the first list. C contributes 1/62 from the second. B contributes 1/62 plus 1/61, about 0.0325, so it ranks first. This formula combines rank positions without comparing the raw scores used by the two search engines.

If two candidates have identical fused scores, define a stable tie order for reproducible evaluation. A reranker can then inspect the query and each passage together. A high rerank score means the passage looks relevant to that question. It does not mean the final answer used it faithfully.

When packing context, inspect whether several top candidates repeat the same rule. If each has the same source and revision, keeping just one may make room for a different condition the user also needs. Keep evaluation split across candidate recall, ordering quality, and final answer support.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
rank_a = ["doc-leave", "doc-expense", "doc-security"]
rank_b = ["doc-expense", "doc-leave", "doc-onboarding"]
def rrf(lists, k=60):
    scores = {}
    for ranking in lists:
        for rank, doc in enumerate(ranking, 1):
            scores[doc] = scores.get(doc, 0) + 1/(k+rank)
    return sorted(scores.items(), key=lambda item: (-item[1], item[0]))
print("rrf top2:", rrf([rank_a, rank_b])[:2])
```

## Engineering practice

Use ranking lists [A, B] and [B, C]. Calculate their fused scores using the workbook rule and verify the top result. Add a tie and describe how ordering is decided.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/06-knowledge-and-retrieval-systems.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 6.4](../../labs/0604-ranking-and-context-selection.md) for the local commands and test scaffold.

## Knowledge check

1. Two documents tie on reciprocal rank fusion. Can their scores alone establish which comes first?
2. Does combining two ranked lists verify a passage against the question?
3. What is a useful check before packing two chunks from one document?

??? question "Answer guidance"
    1. No. Apply a stable tie-break and record it.
    2. No. Reranking can score query–passage relevance, and factual support needs a separate check.
    3. Check whether the chunks repeat the same evidence or support distinct necessary claims.

## Failure clinic

**Diagnosis exercise:** Does combining two ranked lists verify a passage against the question?

??? question "Diagnosis guidance"
    No. Reranking can score query–passage relevance, and factual support needs a separate check.

## Evidence and further study

- Lewis et al. — [Retrieval-Augmented Generation](https://arxiv.org/abs/2005.11401)
- Karpukhin et al. — [Dense Passage Retrieval](https://arxiv.org/abs/2004.04906)
- Cormack, Clarke, and Büttcher — [Reciprocal Rank Fusion](https://doi.org/10.1145/1571941.1572114)

## Continue

[← Retrieval](03-retrieval.md) · [Course outline](index.md#course-outline){ .study-overview } · [RAG Generation and Citations →](05-rag-generation-and-citations.md)
{: .study-directions .study-directions--footer }
