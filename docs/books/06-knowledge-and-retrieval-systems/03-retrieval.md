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

## Learning objectives

- Explain why retrieval matters using the chapter scenario, not abstract definitions alone.
- Trace how **BM25** and **dense retrieval** interact in the book-level visual.
- Implement or design the bounded practice while holding evaluation cases fixed.
- Diagnose at least two failure modes specific to parent-child retrieval.
- Decide where this chapter's mechanism belongs in a production architecture and what evidence justifies it.

!!! note "Enduring principle"
    Retrieval is candidate selection under relevance and policy constraints.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Scoped candidates and query</li><li>Apply relevance ranking</li><li>Measure recall at k</li></ol>

## Core concepts

The concepts form a system, not a vocabulary list. Read each section below before attempting the practice exercise.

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

**Book scenario:** An enterprise assistant must answer from authorized policies and cite the exact passages used.

**Situation:** The enterprise assistant must retrieve authorized policy passages for hybrid employee queries mixing IDs and natural language.

**Baseline:** BM25 only—misses paraphrases; dense only—misses policy numbers.

**Application:** Implement lexical and vector baselines, compute recall@k on labeled set, add query rewriting and parent-child chunk retrieval for long policies.

**Test cases:** (1) Normal: "PTO accrual cap 240." (2) Boundary: parent doc updated but child chunks stale. (3) Adversarial: retrieved doc user lacks ACL to read.

**Measurement:** Recall@5 and MRR per query type; ACL-filtered recall (should exclude forbidden docs entirely).

**Design question:** When does parent-child retrieval beat flat chunking on update frequency?

## Follow the code

Run this short Python demonstration of **retrieval**. Identify the input, the decision or calculation, and the printed result.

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

Predict the result before you run it. Change one input, then explain the resulting difference using the mechanism from the worked example.

For a longer implementation, run the [course code sample](../../code-samples/06-hybrid-rag.py). Documents appearing high in both rankings receive the strongest reciprocal-rank-fusion scores.

## Engineering practice

**Build:** Implement lexical and vector baselines and calculate recall@k.

Work in three passes tailored to this chapter:

1. **Baseline:** Implement the task without bm25 and record quality, latency, and failure cases.
2. **Mechanism:** Add dense retrieval while keeping inputs and evaluation fixed; note what changed in intermediate state.
3. **Judgment:** Compare outcomes on normal, boundary, and adversarial cases; document when retrieval earns its operational cost.

Capture assumptions, test cases, results, and one architecture decision record. A successful lab explains *why* behavior changed, not merely that the program ran.

**Section checkpoint**

Compare two ranked lists and trace how reciprocal rank fusion combines them.

Compare your prediction with the chapter demonstration and explain which input changed the result. The [course notebook](../../assets/notebooks/06-knowledge-and-retrieval-systems.ipynb){ download } contains the runnable examples and a checked experiment. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

## Spec-driven habit

Every chapter lab pairs reading with **executable acceptance**. Before implementing book 6.3 — retrieval:

1. Draft cases in `test_lab.py` or `specs/lab-0603.yaml`.
2. Use [Cursor Plan/Agent](https://cursor.com/) with "read spec first, then minimal diff".
3. Or use [OpenSpec](https://openspec.dev/) `/opsx:propose` so requirements live in `openspec/` next to code.

→ [Spec-driven workflow guide](../../getting-started/spec-driven-workflow.md) · [Lab 6.3](../../labs/0603-retrieval.md)


## Architecture lens

For a production design in **Knowledge and Retrieval Systems**, make the following explicit for **retrieval**:

| Concern | Question to answer |
|---|---|
| **Ownership** | Which service owns bm25 versus downstream consumers of its output? |
| **Contract** | What typed inputs, outputs, errors, and version does the hybrid search boundary expose? |
| **Evidence** | Which eval slices prove retrieval meets requirements before and after each release? |
| **Security** | What untrusted data crosses the parent-child retrieval boundary and how is it sanitized or authorized? |
| **Operations** | What is logged at this chapter's transition, what triggers retry or rollback, and what is cached? |
| **Economics** | Which resource—tokens, retrieval calls, GPU seconds, human review—dominates cost for this mechanism? |

## Failure clinic

**Diagnosis exercise:** How does hybrid search help policy number plus paraphrase queries?

??? question "Diagnosis guidance"
    Lexical hits IDs, dense hits paraphrase—fusion covers both.

Reproduce failures at the chapter boundary—do not debug only final output.

| Failure | Symptom | Likely cause | First response |
|---|---|---|---|
| **Baseline illusion** | The system looks fine on demo prompts but fails on the book scenario | Evaluation cases do not cover bm25 or dense retrieval | Add the chapter's normal, boundary, and adversarial cases before tuning |
| **Mechanism mismatch** | Adding complexity does not improve the measured outcome | retrieval is applied at the wrong layer or without fixing inputs | Trace the lecture’s mechanism diagram and verify the transition this chapter owns |
| **Silent degradation** | Outputs remain fluent while decisions become wrong | Failure in parent-child retrieval without observability at that boundary | Log intermediate state, version config, and compare against the baseline |
| **Operational drift** | Quality changes after deploy though prompts are unchanged | Data, permissions, or upstream bm25 behavior shifted | Pin versions, inspect ingestion and policy filters, re-run slice evals |

Compare lexical, dense, sparse, hybrid, filtered, multi-query, parent-child, and late-interaction retrieval. When triaging, preserve authorized, minimized evidence and the model or index version. Keep raw content inside its approved access and retention policy.

## Evolution lens

- **Yesterday:** Manual playbooks, brittle rules, or single-pass models handled parts of retrieval without explicit bm25.
- **Today:** Engineering teams implement retrieval as testable components with baselines, typed boundaries, and stage-specific evaluation.
- **Tomorrow:** Better automation may reduce toil, but parent-child retrieval and governance constraints will still require explicit design.
- **What survives:** Retrieval is candidate selection under relevance and policy constraints.

## Knowledge check

1. Why is retrieval candidate selection under policy constraints?
2. How does hybrid search help policy number plus paraphrase queries?
3. What single-channel baseline should hybrid beat?

??? question "Answer guidance"
    Q1: Must enforce relevance and authorization before generation. Q2: Lexical hits IDs, dense hits paraphrase—fusion covers both. Q3: BM25-only or dense-only on labeled 30-query set.

## Mastery questions

??? tip "Model answers (proficient level)"
        1. **Explain BM25 without jargon and give a counterexample.**
       *Proficient answer:* bm25 ranks documents by weighted term frequency with length normalization and term-frequency saturation. Counterexample: applying it when the task is fully deterministic and cheaper to hard-code.
    2. **Compare dense retrieval with parent-child retrieval using quality, cost, latency, and risk.**
       *Proficient answer:* dense retrieval embeds queries and documents into the same vector space and returns nearest neighbors by similarity; parent–child retrieval indexes small child chunks for precision but returns parent sections for generation context. Trade quality gains against operational and security cost on the chapter scenario.
    3. **Design a minimal experiment that tests the chapter's central claim.**
       *Proficient answer:* Fix a baseline and three cases (normal, boundary, adversarial). Add only the chapter mechanism, measure one task metric plus cost/latency, and pre-register what result would falsify the claim.
    4. **Identify which component should own validation, authorization, and observability.**
       *Proficient answer:* Validation belongs at the typed boundary after dense retrieval; authorization before any side effect or retrieval of restricted data; observability at the transition retrieval introduces in the mechanism diagram.
    5. **State what would remain true if today's leading libraries and vendors disappeared.**
       *Proficient answer:* Retrieval is candidate selection under relevance and policy constraints.

## Self-assessment rubric

| Level | Evidence |
|---|---|
| Not yet | Can repeat terms but cannot trace the visual or predict the sample. |
| Developing | Can explain the mechanism and complete the normal case with help. |
| Proficient | Can implement the exercise, diagnose a failure, and compare a baseline. |
| Transfer | Can defend an architecture choice in a new domain with evaluation evidence. |

## Evidence and further study

- Lewis et al. — Retrieval-Augmented Generation
- Karpukhin et al. — Dense Passage Retrieval

## Continue

[← Document Ingestion](02-document-ingestion.md) · [Course outline](index.md#course-outline){ .study-overview } · [Ranking and Context Selection →](04-ranking-and-context-selection.md)
{: .study-directions .study-directions--footer }
