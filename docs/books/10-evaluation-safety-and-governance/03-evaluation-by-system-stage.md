# 10.3 — Evaluation by System Stage

<p class="study-position" data-course="10-evaluation-safety-and-governance" data-lecture="03-evaluation-by-system-stage.md">Stage evaluation and security · Lecture 3 of 6</p>

[← Metrics and Human Judgment](02-metrics-and-human-judgment.md) · [Course outline](index.md#course-outline){ .study-overview } · [Security of AI Systems →](04-security-of-ai-systems.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Requirements and judgment**

    - [Evaluation as Requirements](01-evaluation-as-requirements.md)
    - [Metrics and Human Judgment](02-metrics-and-human-judgment.md)

    **Stage evaluation and security**

    - **Evaluation by System Stage** (current)
    - [Security of AI Systems](04-security-of-ai-systems.md)

    **Risk and governance**

    - [Responsible AI and Risk](05-responsible-ai-and-risk.md)
    - [Governance and Assurance](06-governance-and-assurance.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/10-evaluation-safety-and-governance.ipynb){ download } · Use the exercise under **Lecture 03**.

## Before you begin

- Test experience with model-backed systems, or Courses 05–09
- Statistics intuition
- Threat-model basics

## Why this chapter exists

Evaluate ingestion, retrieval, generation, tools, agents, UX, latency, cost, and business outcomes separately and together.

## Locate the failure before editing the prompt

An eligibility exception is correctly fetched but discarded during context assembly. The answer is then wrong despite a successful retrieval hit.

Measure retrieval, assembly, and final output separately. A trace that names the selected evidence can identify the broken stage. Freeze the failing example so a later prompt change cannot conceal the regression.

!!! note "Enduring principle"
    Stage-specific evaluation makes failures diagnosable and improvements attributable.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Retrieval, generation and validation</li><li>Score each stage</li><li>Locate the first failure</li></ol>

## Core concepts

### Component Evals

Component evals test retrieval, generation, tools, and UX stages independently before end-to-end runs. They localize failures. See the [Component Evals concept card](../../concepts/cards/component-evals.md).

**Example:** Retrieval recall@10 evaluated separately from answer faithfulness on same queries.

**Evidence of understanding:** Build failure attribution matrix mapping end-to-end misses to component scores.

### Retrieval Metrics

Retrieval metrics—recall@k, MRR, nDCG—measure candidate set quality before generation sees it. See the [Retrieval Metrics concept card](../../concepts/cards/retrieval-metrics.md).

**Example:** High recall@20 with poor faithfulness suggests generation issue, not retrieval.

**Evidence of understanding:** Report recall@5, @10, @20 on fixed query set each index version.

### Faithfulness

Faithfulness checks that generated statements are entailed by retrieved evidence, not hallucinated additions. It is separate from fluency or user satisfaction. See the [Faithfulness concept card](../../concepts/cards/faithfulness.md).

**Example:** Correct tone but wrong deductible amount is unfaithful despite readable prose.

**Evidence of understanding:** Use NLI or human rubric on 100 answers; require faithfulness ≥ threshold for release.

### Tool Success

Tool success rate tracks correct schema, auth, execution, and useful results from tool calls. It isolates integration failures from model reasoning. See the [Tool Success concept card](../../concepts/cards/tool-success.md).

**Example:** 60% tool success with high answer quality still blocks reliable agents.

**Evidence of understanding:** Log tool error taxonomy—validation, timeout, 403—and set minimum success rate gate.

### End-To-End Evals

End-to-end evals measure full pipeline outcomes on realistic inputs including latency and cost. See the [End-To-End Evals concept card](../../concepts/cards/end-to-end-evals.md).

**Example:** User question to cited answer passes only if retrieval, generation, and citation all succeed.

**Evidence of understanding:** Run weekly end-to-end suite with production config hash in report.

## Worked example

**Situation:** RAG assistant fails in production; team argues whether retrieval, generation, or tools caused it.

**Baseline:** End-to-end thumbs-up/down only.

**Application:** Build failure attribution matrix: ingestion, retrieval recall, rerank, generation faithfulness, tool success, UX; run component evals with frozen downstream gold inputs.

**Test cases:** (1) Normal: retrieval fails, generation good. (2) Boundary: all components pass component tests but E2E fails interaction. (3) Adversarial: metric gaming by overfitting reranker to eval queries.

**Measurement:** Component pass rates, attributed failure percentage, fix validation on targeted slice.

**Design question:** Which component eval would you run first given wrong citations but right topic?

## Worked walkthrough

### Find the first stage that lost the correct result

In the first fixture, the expected authorized passage never reaches the response stage. Check whether it was indexed and then whether retrieval ranked it. In the second, retrieval succeeds but the answer does not match the passage. The first false stage is now grounding. In the third, the claim matches but its output shape fails validation.

Record these stages per request. A low average retrieval score cannot explain a wrong number in a particular case where the right passage was present. Conversely, a correct answer guessed from model memory does not establish that retrieval worked. Keep stage labels independent of the final aggregate.

An end-to-end evaluation checks that inputs and outputs fit together as a user experiences them. A component test helps locate a fix. When a particular cohort regresses, inspect its traces for the first point where the expected record differs, then replay the whole journey after changing that component.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
cases = [
    {"id": "scope", "retrieved": False, "grounded": False, "valid": False},
    {"id": "source", "retrieved": True, "grounded": False, "valid": False},
    {"id": "schema", "retrieved": True, "grounded": True, "valid": False},
]
stages = ("retrieved", "grounded", "valid")
location = {row["id"]: next((stage for stage in stages if not row[stage]), None) for row in cases}
assert location == {"scope": "retrieved", "source": "grounded", "schema": "valid"}
print("first failing stage per case", location)
```

**Read the result.** Look for the first failed check within each request. A low average score at one stage does not establish that it caused a different request's failure.

## Engineering practice

Add a case with correct retrieval and an invalid response shape. Show the first failing stage, then compare that diagnosis with an overall pass count.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/10-evaluation-safety-and-governance.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 10.3](../../labs/1003-evaluation-by-system-stage.md) for the local commands and test scaffold.

## Knowledge check

1. A correct source is absent from the top results. Which stage failed first?
2. The source is present but the final answer misstates its number. Where do you investigate next?
3. Why keep a full journey check alongside both stage checks?

??? question "Answer guidance"
    1. Retrieval, assuming the source was available and authorized.
    2. Check grounding and citation verification against the exact returned passage.
    3. Interactions can fail even when isolated components pass.

## Failure clinic

**Diagnosis exercise:** The source is present but the final answer misstates its number. Where do you investigate next?

??? question "Diagnosis guidance"
    Check grounding and citation verification against the exact returned passage.

## Evidence and further study

- NIST AI Risk Management Framework
- OWASP guidance for LLM applications
- Task-specific evaluation research

## Continue

[← Metrics and Human Judgment](02-metrics-and-human-judgment.md) · [Course outline](index.md#course-outline){ .study-overview } · [Security of AI Systems →](04-security-of-ai-systems.md)
{: .study-directions .study-directions--footer }
