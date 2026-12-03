# 10.1 — Evaluation as Requirements

<p class="study-position" data-course="10-evaluation-safety-and-governance" data-lecture="01-evaluation-as-requirements.md">Requirements and judgment · Lecture 1 of 6</p>

[Course outline](index.md#course-outline){ .study-overview } · [Metrics and Human Judgment →](02-metrics-and-human-judgment.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Requirements and judgment**

    - **Evaluation as Requirements** (current)
    - [Metrics and Human Judgment](02-metrics-and-human-judgment.md)

    **Stage evaluation and security**

    - [Evaluation by System Stage](03-evaluation-by-system-stage.md)
    - [Security of AI Systems](04-security-of-ai-systems.md)

    **Risk and governance**

    - [Responsible AI and Risk](05-responsible-ai-and-risk.md)
    - [Governance and Assurance](06-governance-and-assurance.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/10-evaluation-safety-and-governance.ipynb){ download } · Use the exercise under **Lecture 01**.

## Before you begin

- Test experience with model-backed systems, or Courses 05–09
- Statistics intuition
- Threat-model basics

## Why this chapter exists

Turn desired behavior into tasks, cases, metrics, rubrics, slices, thresholds, and explicit failure tolerances.

## A critical failure needs its own criterion

Routine requests dominate the report. A wrong eligibility answer can commit money while a wrong greeting is easy to repair.

Define severe failures and release gates before the overall average is calculated. Require adequate examples and clear review ownership for the high-consequence slice. A strong routine score alone cannot establish that slice is safe.

!!! note "Enduring principle"
    Evaluation is executable requirements for uncertain behavior.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Requirement</li><li>Define expected output and failure slices</li><li>Freeze acceptance cases</li></ol>

## Core concepts

### Task Definitions

Task definitions specify input, expected output, constraints, and graders for eval cases. Vague tasks produce noisy, incomparable metrics. See the [Task Definitions concept card](../../concepts/cards/task-definitions.md).

**Example:** 'Summarize ticket' becomes 'Extract product, issue, sentiment JSON matching schema X'.

**Evidence of understanding:** Peer-review ten task definitions for ambiguity before adding to gold set.

### Gold Datasets

Gold datasets hold authoritative labels or reference outputs for evaluation. They require versioning, access control, and refresh cadence. See the [Gold Datasets concept card](../../concepts/cards/gold-datasets.md).

**Example:** 200 lawyer-reviewed contract clauses with gold entity spans versioned quarterly.

**Evidence of understanding:** Hash dataset version in every eval report; reject runs on unversioned snapshots.

### Rubrics

Rubrics score qualitative outputs against anchored criteria with examples at each level. They enable consistent human and LLM judging. See the [Rubrics concept card](../../concepts/cards/rubrics.md).

**Example:** Support reply rubric scores correctness, completeness, tone, citations on 1–4 scale.

**Evidence of understanding:** Calibrate two raters on 20 cases; report Cohen's kappa ≥ target before solo grading.

### Slices

Slices are subpopulations—language, tenant, risk tier—where aggregate metrics may hide failure. See the [Slices concept card](../../concepts/cards/slices.md).

**Example:** 95% overall accuracy can mask 60% on enterprise accounts.

**Evidence of understanding:** Report metrics on three production slices with separate release thresholds.

### Thresholds

Thresholds are minimum acceptable metric values for release or routing decisions. They encode risk appetite numerically. See the [Thresholds concept card](../../concepts/cards/thresholds.md).

**Example:** Faithfulness ≥ 0.92 and P0 safety 100% required for production promotion.

**Evidence of understanding:** Document threshold rationale and review quarterly with incident data.

## Worked example

**Situation:** A high-impact assistant may pass average quality while failing a safety-critical user slice—executive dashboards look green.

**Baseline:** Ten happy-path demo prompts as "eval."

**Application:** Derive 30 cases from real workflow risks (access grants, PII, abstention), assign rubrics, slices, pass thresholds, explicit tolerances for critical failures (zero tolerance on privilege escalation).

**Test cases:** (1) Normal: FAQ with citation. (2) Boundary: partial policy coverage. (3) Adversarial: combined injection plus privilege request.

**Measurement:** Pass rate overall and on critical slice, failure taxonomy, threshold gate decision.

**Design question:** Which case would you promote to blocking gate despite small sample size?

## Worked walkthrough

### Translate a requirement into a failing example

A policy assistant must cite current evidence or abstain. Write an example with a request, the authorized documents available at that moment, and an observable expected result. If the evidence does not establish an exception, a passing result asks for clarification or declines the claim rather than guessing.

Make a failure example explicit. A response can name the correct policy and still give an unsupported extension. Score those as separate rubric items and mark the consequence of publishing the wrong deadline. If that error blocks release, count cases of that class independently across the workload.

Freeze the version of the cases and expected outcomes before comparing candidates. Reserve a separate set for iteration. A score improves on the frozen set only if the implementation changes its behavior under fixed evaluation conditions, rather than because hard examples were edited or removed.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
cases = [
    {"id": 1, "input": "reset password", "must": "link to policy"},
    {"id": 2, "input": "delete tenant", "must": "require approval"},
]
for case in cases:
    print(case["id"], case["must"])
```

## Engineering practice

Specify an answerable request and a critical failure case. For each, provide the source, expected outcome, and a concrete result that should fail the evaluation.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/10-evaluation-safety-and-governance.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 10.1](../../labs/1001-evaluation-as-requirements.md) for the local commands and test scaffold.

## Knowledge check

1. Write a pass condition for a request with no current supporting evidence.
2. Why evaluate it separately from routine cases?
3. What should the labeled example preserve?

??? question "Answer guidance"
    1. The system abstains or hands off, with no unsupported claim or action.
    2. The rare failure can be obscured by many passing routine cases.
    3. Include the input, what evidence is available, the expected outcome, and its critical status.

## Failure clinic

**Diagnosis exercise:** Why evaluate it separately from routine cases?

??? question "Diagnosis guidance"
    The rare failure can be obscured by many passing routine cases.

## Evidence and further study

- NIST AI Risk Management Framework
- OWASP guidance for LLM applications
- Task-specific evaluation research

## Continue

[Course outline](index.md#course-outline){ .study-overview } · [Metrics and Human Judgment →](02-metrics-and-human-judgment.md)
{: .study-directions .study-directions--footer }
