# 6.1 — Knowledge Outside the Model

<p class="study-position" data-course="06-knowledge-and-retrieval-systems" data-lecture="01-knowledge-outside-the-model.md">Knowledge strategy and ingestion · Lecture 1 of 6</p>

[Course outline](index.md#course-outline){ .study-overview } · [Document Ingestion →](02-document-ingestion.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Knowledge strategy and ingestion**

    - **Knowledge Outside the Model** (current)
    - [Document Ingestion](02-document-ingestion.md)

    **Retrieval and reranking**

    - [Retrieval](03-retrieval.md)
    - [Ranking and Context Selection](04-ranking-and-context-selection.md)

    **Grounded answers and enterprise constraints**

    - [RAG Generation and Citations](05-rag-generation-and-citations.md)
    - [Advanced and Enterprise RAG](06-advanced-and-enterprise-rag.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/06-knowledge-and-retrieval-systems.ipynb){ download } · Use the exercise under **Lecture 01**.

## Before you begin

- Courses 03–05 or equivalent experience
- Embeddings and search
- Structured model output

## Why this chapter exists

Decide among direct context, search, databases, knowledge graphs, RAG, fine-tuning, and deterministic rules.

## A policy is state that can change

An employee made a purchase on Sunday and asks on Tuesday. The latest policy alone gives the wrong number for one of those dates.

Persist effective dates outside the model and resolve which revision applies to the requested event. Hold the question fixed and change the event date. The evidence selection should change even if the model and prompt stay identical.

!!! note "Enduring principle"
    Put knowledge in the component best suited to update, govern, query, and verify it.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Question</li><li>Look up external evidence</li><li>Answer with a source or abstain</li></ol>

## Core concepts

### Knowledge Freshness

Knowledge freshness measures how current stored facts are relative to the real world. Stale indexes cause confident wrong answers until re-ingestion catches up. See the [Knowledge Freshness concept card](../../concepts/cards/knowledge-freshness.md).

**Example:** A travel policy updated yesterday is invisible if the index last synced last month.

**Evidence of understanding:** Track max document age in retrieved sets and alert when any source exceeds SLA staleness.

### Grounding

Grounding ties model statements to verifiable evidence—retrieved passages, database rows, tool outputs. Ungrounded generation is speculation presented as fact. See the [Grounding concept card](../../concepts/cards/grounding.md).

**Example:** Support answers should quote the ticket macro article that authorizes the refund step.

**Evidence of understanding:** Measure percent of claims with valid citations on a labeled answer set.

### Structured Data

Structured data lives in tables, APIs, and graphs with typed fields—better for precise queries than prose retrieval. Hybrid systems route quantitative questions to SQL, not RAG alone. See the [Structured Data concept card](../../concepts/cards/structured-data.md).

**Example:** 'How many open P1 incidents?' needs a database query, not semantic search over runbooks.

**Evidence of understanding:** Route ten numeric questions to structured tools and verify answers match ground truth.

### Retrieval

Retrieval selects candidate evidence from a corpus given a query before ranking and generation. It is candidate generation under relevance and policy constraints—not the final answer. See the [Retrieval concept card](../../concepts/cards/retrieval.md).

**Example:** Hybrid retrieval returns 20 chunks for reranking; generation never sees the full million-document index.

**Evidence of understanding:** Report recall@20 on a labeled query set before tuning downstream prompts.

### Fine-Tuning

Fine-tuning adapts pretrained weights with supervised or preference data when prompts and RAG cannot stabilize behavior. It trades generality and ops simplicity for targeted changes. See the [Fine-Tuning concept card](../../concepts/cards/fine-tuning.md).

**Example:** Support tone and escalation policy may need SFT when prompts drift across thousands of ticket types.

**Evidence of understanding:** Compare fine-tuned and prompt-only models on held-out behavioral eval with rollback plan.

## Worked example

**Situation:** An enterprise assistant must answer from authorized policies and cite exact passages—product debates RAG vs fine-tuning vs bigger context.

**Baseline:** Stuff entire policy PDF into prompt—expensive and still stale.

**Application:** Classify ten requirements (freshness, authorization, structured lookup, style, math) to correct mechanism: retrieval, SQL, tools, fine-tune, or rules; document governance for each.

**Test cases:** (1) Normal: weekly-updated FAQ. (2) Boundary: numeric entitlement needing database query. (3) Adversarial: requirement for legally provable citation from signed PDF page.

**Measurement:** Correct mechanism assignment vs expert review; projected cost and freshness SLA per choice.

**Design question:** Which requirement forces retrieval even if fine-tuning improves tone?

## Worked walkthrough

### Choose the source that can establish the claim

A user asks for three things: today's headcount, the exact handbook page for an expense rule, and a clearer explanation of the reimbursement process. Headcount requires an authorized query to the current system of record. The policy citation needs an effective document revision and a page or passage locator. A wording change can be evaluated with a prompt and examples after the facts are supplied.

Fine-tuning updates model behavior through examples. It does not give the model a reliable way to look up a fact that changed yesterday. If the source owner changed the cap this morning, the system should read the active record and cite it. If the authorized source is unavailable, a transparent handoff is a valid outcome.

Make a table mapping request to source, freshness, permission, and evidence needed. Benchmark competing mechanisms on the same user questions. If a whole document fits and is authorized, direct context may work well. Retrieval becomes valuable when the collection is larger, changes often, or requires narrowing evidence for each person.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
requirements = [
    ("cite exact page", "RAG"),
    ("friendly tone", "prompt/finetune"),
    ("live headcount", "SQL tool"),
]
for req, mechanism in requirements:
    print({"requirement": req, "mechanism": mechanism})
```

## Engineering practice

Match three requests to data sources: today's count, the exact page of a handbook, and a friendlier draft. Explain what would make each answer checkable.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/06-knowledge-and-retrieval-systems.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 6.1](../../labs/0601-knowledge-outside-the-model.md) for the local commands and test scaffold.

## Knowledge check

1. A user asks for today's headcount. What kind of source supports that answer?
2. For a citation to the exact policy page, what must retrieval preserve?
3. Which option would you try for tone when policy facts are already correct?

??? question "Answer guidance"
    1. Use an authorized query to the current system of record.
    2. Preserve the document revision and page or passage locator.
    3. Start with a prompt and examples, then measure whether the behavior warrants training.

## Failure clinic

**Diagnosis exercise:** For a citation to the exact policy page, what must retrieval preserve?

??? question "Diagnosis guidance"
    Preserve the document revision and page or passage locator.

## Evidence and further study

- Lewis et al. — [Retrieval-Augmented Generation](https://arxiv.org/abs/2005.11401)
- Karpukhin et al. — [Dense Passage Retrieval](https://arxiv.org/abs/2004.04906)
- Cormack, Clarke, and Büttcher — [Reciprocal Rank Fusion](https://doi.org/10.1145/1571941.1572114)

## Continue

[Course outline](index.md#course-outline){ .study-overview } · [Document Ingestion →](02-document-ingestion.md)
{: .study-directions .study-directions--footer }
