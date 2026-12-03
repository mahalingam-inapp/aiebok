# 6.6 — Advanced and Enterprise RAG

<p class="study-position" data-course="06-knowledge-and-retrieval-systems" data-lecture="06-advanced-and-enterprise-rag.md">Grounded answers and enterprise constraints · Lecture 6 of 6</p>

[← RAG Generation and Citations](05-rag-generation-and-citations.md) · [Course outline](index.md#course-outline){ .study-overview } · [Course project →](index.md#course-project)
{: .study-directions }

??? note "Jump to a lecture"

    **Knowledge strategy and ingestion**

    - [Knowledge Outside the Model](01-knowledge-outside-the-model.md)
    - [Document Ingestion](02-document-ingestion.md)

    **Retrieval and reranking**

    - [Retrieval](03-retrieval.md)
    - [Ranking and Context Selection](04-ranking-and-context-selection.md)

    **Grounded answers and enterprise constraints**

    - [RAG Generation and Citations](05-rag-generation-and-citations.md)
    - **Advanced and Enterprise RAG** (current)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/06-knowledge-and-retrieval-systems.ipynb){ download } · Use the exercise under **Lecture 06**.

## Before you begin

- Courses 03–05 or equivalent experience
- Embeddings and search
- Structured model output

## Why this chapter exists

Study graph, multi-hop, adaptive, and agentic retrieval together with tenancy, freshness, security, resilience, and cost.

## One index, two audiences

A finance-only reviewer note explains an exception. A regular employee should see the approved policy, while a finance reviewer can see both sources.

Apply access controls before retrieval or context assembly and maintain separate verification cases per role. Review caches, indexing refresh, and logs because an answer can be correct while evidence crosses an audience boundary.

!!! note "Enduring principle"
    Advanced orchestration cannot compensate for weak data, retrieval, authorization, or evaluation.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Trusted identity and current policy</li><li>Enforce scope at query time</li><li>Trace access and retrieval</li></ol>

## Core concepts

### Graph Rag

Graph RAG combines knowledge graphs with retrieval so multi-hop relations traverse explicit edges. It helps when answers require chained entity relationships. See the [Graph Rag concept card](../../concepts/cards/graph-rag.md).

**Example:** 'Which vendor supplies part X used in product Y?' may need graph traversal, not one vector search.

**Evidence of understanding:** Compare multi-hop question accuracy versus flat chunk retrieval on ten linked-entity queries.

### Multi-Hop Retrieval

Multi-hop retrieval gathers evidence across sequential lookups when no single passage contains the answer. Orchestration must avoid error propagation from early hops. See the [Multi-Hop Retrieval concept card](../../concepts/cards/multi-hop-retrieval.md).

**Example:** Finding budget owner requires hop one: project ID → department; hop two: department → approver.

**Evidence of understanding:** Measure end-to-end accuracy and per-hop recall on labeled multi-hop questions.

### Adaptive Rag

Adaptive RAG chooses retrieval depth, query rewrite, or no retrieval based on question type and confidence. It saves cost on simple queries while going deep on hard ones. See the [Adaptive Rag concept card](../../concepts/cards/adaptive-rag.md).

**Example:** Greetings skip retrieval; compliance questions trigger hybrid search plus rerank.

**Evidence of understanding:** Compare average latency and accuracy versus always-retrieve baseline on mixed query set.

### Authorization

Authorization ensures retrieved and acted-upon data respects user permissions—not just authentication. RAG without authZ leaks restricted documents into answers. See the [Authorization concept card](../../concepts/cards/authorization.md).

**Example:** An employee should not retrieve executive compensation docs via semantic search without role checks.

**Evidence of understanding:** Run queries as low-privilege users and confirm zero restricted chunks appear in context.

### Freshness

Freshness policies define acceptable document age, re-ingest cadence, and TTL for cached answers. Regulated domains often require sub-daily updates for policy corpora. See the [Freshness concept card](../../concepts/cards/freshness.md).

**Example:** Benefits enrollment answers must exclude documents marked superseded after open enrollment ends.

**Evidence of understanding:** Reject or downgrade chunks where ingest_timestamp exceeds freshness SLA for the topic.

## Worked example

**Situation:** Enterprise RAG must support multi-hop questions, tenant isolation, and adaptive retrieval while staying within cost caps.

**Baseline:** Single-pass retrieve-then-generate for every query—expensive on simple lookups.

**Application:** Threat-model tenancy and injection, implement adaptive router (simple vs multi-hop), graph links for related policies, freshness timestamps, complete architecture studio exercise.

**Test cases:** (1) Normal: single-hop FAQ. (2) Boundary: multi-hop across leave and payroll policies. (3) Adversarial: cross-tenant ID in retrieved metadata.

**Measurement:** Cost per query type, tenant leak tests (zero tolerance), end-to-end accuracy on multi-hop slice.

**Design question:** What failure cannot be fixed by adding another retrieval hop?

## Worked walkthrough

### Route a question that needs two pieces of evidence

PTO cap can be resolved from one current passage. PTO carryover for employees above a tenure threshold may require both a tenure definition and a carryover policy. Figure out which evidence pieces are required before choosing a retrieval path. A longer list from single-hop search can still contain several copies of the same incomplete answer.

An adaptive system may use a cheaper first pass and escalate when it recognizes a missing dependency. In the fixture, the costs are one and four arbitrary units. To evaluate routing, compare verified support and cost on both the simple and multi-source cases. Verify that a heuristic escalation rule actually catches paraphrases of the harder question.

Graph edges can record useful relationships, such as which rule applies in a region. Each hop still needs permission and a current source. An expired edge could make the path look complete while applying yesterday's restriction. If necessary evidence is missing, stop the answer and hand off rather than traversing unrelated sources.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
routes = {"simple": {"hops": 1, "cost": 1}, "multi": {"hops": 3, "cost": 4}}
def adaptive(query):
    return "multi" if "and also" in query or "depending on" in query else "simple"
queries = ["PTO cap?", "PTO cap and carryover depending on tenure"]
for q in queries:
    r = adaptive(q)
    print({"query": q, "route": r, "cost_units": routes[r]["cost"]})
```

## Engineering practice

Use the single-limit and tenure-dependent questions from the demo. Compare the chosen route and cost and specify a case where the cheap route should hand off.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/06-knowledge-and-retrieval-systems.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 6.6](../../labs/0606-advanced-and-enterprise-rag.md) for the local commands and test scaffold.

## Knowledge check

1. A policy question needs both a tenure rule and a carryover limit. Why might the simple path fail?
2. Which comparison would justify routing just those questions to the more expensive path?
3. What condition must both paths enforce before generation?

??? question "Answer guidance"
    1. One retrieved passage may supply only one of the two facts.
    2. Check both paths on the same single-source and multi-source questions, measuring answer support and extra cost.
    3. Use only evidence the requester is authorized to see.

## Failure clinic

**Diagnosis exercise:** Which comparison would justify routing just those questions to the more expensive path?

??? question "Diagnosis guidance"
    Check both paths on the same single-source and multi-source questions, measuring answer support and extra cost.

## Evidence and further study

- Lewis et al. — [Retrieval-Augmented Generation](https://arxiv.org/abs/2005.11401)
- Karpukhin et al. — [Dense Passage Retrieval](https://arxiv.org/abs/2004.04906)
- Cormack, Clarke, and Büttcher — [Reciprocal Rank Fusion](https://doi.org/10.1145/1571941.1572114)

## Continue

[← RAG Generation and Citations](05-rag-generation-and-citations.md) · [Course outline](index.md#course-outline){ .study-overview } · [Course project →](index.md#course-project)
{: .study-directions .study-directions--footer }
