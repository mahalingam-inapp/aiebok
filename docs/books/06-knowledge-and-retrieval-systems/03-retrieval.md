# 6.3 — Retrieval

<p class="study-position" data-course="06-knowledge-and-retrieval-systems" data-lecture="03-retrieval.md">Retrieval and reranking · Lecture 3 of 6</p>

[← Document Ingestion](02-document-ingestion.md) · [Course outline](index.md#course-outline){ .study-overview } · [Ranking and Context Selection →](04-ranking-and-context-selection.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Knowledge strategy and ingestion**

    - [Knowledge Outside the Model](01-knowledge-outside-the-model.md)
    - [Document Ingestion](02-document-ingestion.md)

    **Retrieval and reranking**

    - **Retrieval** (current)
    - [Ranking and Context Selection](04-ranking-and-context-selection.md)

    **Grounded answers and enterprise constraints**

    - [RAG Generation and Citations](05-rag-generation-and-citations.md)
    - [Advanced and Enterprise RAG](06-advanced-and-enterprise-rag.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/06-knowledge-and-retrieval-systems.ipynb){ download } · Use the exercise under **Lecture 03**.

## Before you begin

- Courses 03–05 or equivalent experience
- Embeddings and search
- Structured model output

## Why this chapter exists

Compare lexical, dense, sparse, hybrid, filtered, multi-query, parent-child, and late-interaction retrieval.

## The right amount for the wrong expense

Searching for ‘field allowance’ returns a travel note because it contains both words. The reimbursement policy uses ‘approved field work’.

Compare lexical, dense, and filtered retrieval for this labeled query. Look at top-K recall before changing generation. If the necessary policy never arrives, a more fluent model can only conceal the upstream failure.

!!! note "Enduring principle"
    Retrieval is candidate selection under relevance and policy constraints.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Scoped candidates and query</li><li>Apply relevance ranking</li><li>Measure recall at k</li></ol>

## Core concepts

### BM25

BM25 ranks documents by weighted term frequency with length normalization and term-frequency saturation. Extra keyword repetition helps less over time compared to raw TF. See the [BM25 concept card](../../concepts/cards/bm25.md).

**Example:** A policy ID in the query should rank the exact section above generic overview pages.

**Evidence of understanding:** Report recall@k on identifier-heavy queries versus a dense-only retriever.

### Dense Retrieval

Dense retrieval embeds queries and documents into the same vector space and returns nearest neighbors by similarity. See the [Dense Retrieval concept card](../../concepts/cards/dense-retrieval.md).

**Example:** A query about 'application unavailable' retrieves 'service is down' without lexical overlap.

**Evidence of understanding:** Build a 30-query eval with paraphrases and hard negatives; report recall@5 and MRR.

### Hybrid Search

Hybrid search combines lexical and dense signals—often via reciprocal rank fusion—when neither alone covers identifiers and paraphrases. See the [Hybrid Search concept card](../../concepts/cards/hybrid-search.md).

**Example:** Fusion surfaces policy IDs lexically while keeping semantic matches for informal phrasing.

**Evidence of understanding:** Show a query where lexical-only and dense-only each miss but fusion succeeds.

### Query Rewriting

Query rewriting transforms requests via expansion, decomposition, or HyDE before retrieval to close vocabulary gaps. See the [Query Rewriting concept card](../../concepts/cards/query-rewriting.md).

**Example:** Expanding 'PTO' to 'paid time off' helps lexical retrievers match handbook language.

**Evidence of understanding:** Compare recall@k with and without rewrite on acronym-heavy queries.

### Parent-Child Retrieval

Parent–child retrieval indexes small child chunks for precision but returns parent sections for generation context. See the [Parent-Child Retrieval concept card](../../concepts/cards/parent-child-retrieval.md).

**Example:** A child bullet may lack the section title needed for a correct answer unless parent is joined.

**Evidence of understanding:** Demonstrate failure with child-only context and fix by returning parent at generation time.

## Worked example

**Situation:** The enterprise assistant must retrieve authorized policy passages for hybrid employee queries mixing IDs and natural language.

**Baseline:** BM25 only—misses paraphrases; dense only—misses policy numbers.

**Application:** Implement lexical and vector baselines, compute recall@k on labeled set, add query rewriting and parent-child chunk retrieval for long policies.

**Test cases:** (1) Normal: "PTO accrual cap 240." (2) Boundary: parent doc updated but child chunks stale. (3) Adversarial: retrieved doc user lacks ACL to read.

**Measurement:** Recall@5 and MRR per query type; ACL-filtered recall (should exclude forbidden docs entirely).

**Design question:** When does parent-child retrieval beat flat chunking on update frequency?

## Worked walkthrough

### Measure candidate selection before judging answers

The fixture's word-overlap search puts document a first for PTO cap. The labeled set contains a, so recall at one is one. If a phrasing with no matching terms puts an irrelevant result first, recall at one becomes zero for that query. Across the two examples the mean would be one half. That describes retrieval, even if a generator sometimes guesses the right answer.

Lexical search is strong on exact terms and rare IDs. Dense search can recover different wording. Use both baselines with the same permitted collection and record who should be able to see each correct source. An irrelevant top result and an unauthorized top result call for different fixes.

When rewriting a query, preserve explicit identifiers, time scope, and constraints from the original. When retrieving a small child passage, carry back only the authorized surrounding section needed to interpret it. The candidate set should reach the next stage with IDs, revisions, and enough context to check what the evidence says.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
documents = {"a": "pto accrual cap is 240 hours", "b": "leave policy overview"}
query = set("pto cap".split())
scores = {name: len(query & set(text.split())) for name, text in documents.items()}
ranked = sorted(scores, key=lambda name: (-scores[name], name))
gold = {"a"}
assert set(ranked[:1]) & gold
print("word overlap rankings", ranked, "recall at 1", len(set(ranked[:1]) & gold) / len(gold))
```

**Read the result.** The correct document ranks first in the fixture. The score is word overlap. When testing a stronger ranker, change the ranker while holding this relevant-document label fixed.

## Engineering practice

Run the ranking fixture on an exact match and a paraphrase. Record the expected source and top result. Add a miss and compute the new recall at one across the queries.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/06-knowledge-and-retrieval-systems.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 6.3](../../labs/0603-retrieval.md) for the local commands and test scaffold.

## Knowledge check

1. Why should exact policy-number queries be included alongside paraphrases?
2. What does recall at one mean for a query with one expected source?
3. How would you judge whether adding dense search helped?

??? question "Answer guidance"
    1. The two query styles test different retrieval strengths.
    2. It is one if the first result is the expected source, zero otherwise.
    3. Compare lexical, dense, and combined rankings on the same labeled queries and compare each query type separately.

## Failure clinic

**Diagnosis exercise:** What does recall at one mean for a query with one expected source?

??? question "Diagnosis guidance"
    It is one if the first result is the expected source, zero otherwise.

## Evidence and further study

- Lewis et al. — [Retrieval-Augmented Generation](https://arxiv.org/abs/2005.11401)
- Karpukhin et al. — [Dense Passage Retrieval](https://arxiv.org/abs/2004.04906)
- Cormack, Clarke, and Büttcher — [Reciprocal Rank Fusion](https://doi.org/10.1145/1571941.1572114)

## Continue

[← Document Ingestion](02-document-ingestion.md) · [Course outline](index.md#course-outline){ .study-overview } · [Ranking and Context Selection →](04-ranking-and-context-selection.md)
{: .study-directions .study-directions--footer }
