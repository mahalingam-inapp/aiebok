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

## Learning objectives

- Explain why evaluation by system stage matters using the chapter scenario, not abstract definitions alone.
- Trace how **component evals** and **retrieval metrics** interact in the book-level visual.
- Implement or design the bounded practice while holding evaluation cases fixed.
- Diagnose at least two failure modes specific to end-to-end evals.
- Decide where this chapter's mechanism belongs in a production architecture and what evidence justifies it.

!!! note "Enduring principle"
    Stage-specific evaluation makes failures diagnosable and improvements attributable.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Retrieval, generation and validation</li><li>Score each stage</li><li>Locate the first failure</li></ol>

## Core concepts

The concepts form a system, not a vocabulary list. Read each section below before attempting the practice exercise.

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

**Book scenario:** A high-impact assistant may pass average quality while failing a safety-critical user slice.

**Situation:** RAG assistant fails in production; team argues whether retrieval, generation, or tools caused it.

**Baseline:** End-to-end thumbs-up/down only.

**Application:** Build failure attribution matrix: ingestion, retrieval recall, rerank, generation faithfulness, tool success, UX; run component evals with frozen downstream gold inputs.

**Test cases:** (1) Normal: retrieval fails, generation good. (2) Boundary: all components pass component tests but E2E fails interaction. (3) Adversarial: metric gaming by overfitting reranker to eval queries.

**Measurement:** Component pass rates, attributed failure percentage, fix validation on targeted slice.

**Design question:** Which component eval would you run first given wrong citations but right topic?

## Follow the code

Run this short Python demonstration of **evaluation by system stage**. Identify the input, the decision or calculation, and the printed result.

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

Predict the result before you run it. Change one input, then explain the resulting difference using the mechanism from the worked example.

For a longer implementation, run the [course code sample](../../code-samples/10-evaluation-slices.py). The release gate depends on both overall performance and perfect performance in the high-risk slice.

## Engineering practice

**Build:** Build a failure attribution matrix for a RAG system.

Work in three passes tailored to this chapter:

1. **Baseline:** Implement the task without component evals and record quality, latency, and failure cases.
2. **Mechanism:** Add retrieval metrics while keeping inputs and evaluation fixed; note what changed in intermediate state.
3. **Judgment:** Compare outcomes on normal, boundary, and adversarial cases; document when evaluation by system stage earns its operational cost.

Capture assumptions, test cases, results, and one architecture decision record. A successful lab explains *why* behavior changed, not merely that the program ran.

**Section checkpoint**

Write separate checks for retrieving evidence and for using it correctly in the final response.

Compare your prediction with the chapter demonstration and explain which input changed the result. The [course notebook](../../assets/notebooks/10-evaluation-safety-and-governance.ipynb){ download } contains the runnable examples and a checked experiment. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

## Spec-driven habit

Every chapter lab pairs reading with **executable acceptance**. Before implementing book 10.3 — evaluation by system stage:

1. Draft cases in `test_lab.py` or `specs/lab-1003.yaml`.
2. Use [Cursor Plan/Agent](https://cursor.com/) with "read spec first, then minimal diff".
3. Or use [OpenSpec](https://openspec.dev/) `/opsx:propose` so requirements live in `openspec/` next to code.

→ [Spec-driven workflow guide](../../getting-started/spec-driven-workflow.md) · [Lab 10.3](../../labs/1003-evaluation-by-system-stage.md)


## Architecture lens

For a production design in **Evaluation, Safety, and Governance**, make the following explicit for **evaluation by system stage**:

| Concern | Question to answer |
|---|---|
| **Ownership** | Which service owns component evals versus downstream consumers of its output? |
| **Contract** | What typed inputs, outputs, errors, and version does the faithfulness boundary expose? |
| **Evidence** | Which eval slices prove evaluation by system stage meets requirements before and after each release? |
| **Security** | What untrusted data crosses the end-to-end evals boundary and how is it sanitized or authorized? |
| **Operations** | What is logged at this chapter's transition, what triggers retry or rollback, and what is cached? |
| **Economics** | Which resource—tokens, retrieval calls, GPU seconds, human review—dominates cost for this mechanism? |

## Failure clinic

**Diagnosis exercise:** How does failure attribution guide fixes?

??? question "Diagnosis guidance"
    Low retrieval recall → fix index before tuning prompts.

Reproduce failures at the chapter boundary—do not debug only final output.

| Failure | Symptom | Likely cause | First response |
|---|---|---|---|
| **Baseline illusion** | The system looks fine on demo prompts but fails on the book scenario | Evaluation cases do not cover component evals or retrieval metrics | Add the chapter's normal, boundary, and adversarial cases before tuning |
| **Mechanism mismatch** | Adding complexity does not improve the measured outcome | evaluation by system stage is applied at the wrong layer or without fixing inputs | Trace the lecture’s mechanism diagram and verify the transition this chapter owns |
| **Silent degradation** | Outputs remain fluent while decisions become wrong | Failure in end-to-end evals without observability at that boundary | Log intermediate state, version config, and compare against the baseline |
| **Operational drift** | Quality changes after deploy though prompts are unchanged | Data, permissions, or upstream component evals behavior shifted | Pin versions, inspect ingestion and policy filters, re-run slice evals |

Evaluate ingestion, retrieval, generation, tools, agents, UX, latency, cost, and business outcomes separately and together. When triaging, preserve authorized, minimized evidence and the model or index version. Keep raw content inside its approved access and retention policy.

## Evolution lens

- **Yesterday:** Manual playbooks, brittle rules, or single-pass models handled parts of evaluation by system stage without explicit component evals.
- **Today:** Engineering teams implement evaluation by system stage as testable components with baselines, typed boundaries, and stage-specific evaluation.
- **Tomorrow:** Better automation may reduce toil, but end-to-end evals and governance constraints will still require explicit design.
- **What survives:** Stage-specific evaluation makes failures diagnosable and improvements attributable.

## Knowledge check

1. Why evaluate stages separately and together?
2. How does failure attribution guide fixes?
3. What baseline evaluates end-to-end only?

??? question "Answer guidance"
    Q1: Isolates fixable boundaries vs interaction bugs. Q2: Low retrieval recall → fix index before tuning prompts. Q3: Single user satisfaction score.

## Mastery questions

??? tip "Model answers (proficient level)"
        1. **Explain component evals without jargon and give a counterexample.**
       *Proficient answer:* component evals test retrieval, generation, tools, and ux stages independently before end-to-end runs. Counterexample: applying it when the task is fully deterministic and cheaper to hard-code.
    2. **Compare retrieval metrics with end-to-end evals using quality, cost, latency, and risk.**
       *Proficient answer:* retrieval metrics—recall@k, mrr, ndcg—measure candidate set quality before generation sees it; end-to-end evals measure full pipeline outcomes on realistic inputs including latency and cost. Trade quality gains against operational and security cost on the chapter scenario.
    3. **Design a minimal experiment that tests the chapter's central claim.**
       *Proficient answer:* Fix a baseline and three cases (normal, boundary, adversarial). Add only the chapter mechanism, measure one task metric plus cost/latency, and pre-register what result would falsify the claim.
    4. **Identify which component should own validation, authorization, and observability.**
       *Proficient answer:* Validation belongs at the typed boundary after retrieval metrics; authorization before any side effect or retrieval of restricted data; observability at the transition evaluation by system stage introduces in the mechanism diagram.
    5. **State what would remain true if today's leading libraries and vendors disappeared.**
       *Proficient answer:* Stage-specific evaluation makes failures diagnosable and improvements attributable.

## Self-assessment rubric

| Level | Evidence |
|---|---|
| Not yet | Can repeat terms but cannot trace the visual or predict the sample. |
| Developing | Can explain the mechanism and complete the normal case with help. |
| Proficient | Can implement the exercise, diagnose a failure, and compare a baseline. |
| Transfer | Can defend an architecture choice in a new domain with evaluation evidence. |

## Evidence and further study

- NIST AI Risk Management Framework
- OWASP guidance for LLM applications
- Task-specific evaluation research

## Continue

[← Metrics and Human Judgment](02-metrics-and-human-judgment.md) · [Course outline](index.md#course-outline){ .study-overview } · [Security of AI Systems →](04-security-of-ai-systems.md)
{: .study-directions .study-directions--footer }
