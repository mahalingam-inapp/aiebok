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

## Learning objectives

- Explain why evaluation as requirements matters using the chapter scenario, not abstract definitions alone.
- Trace how **task definitions** and **gold datasets** interact in the book-level visual.
- Implement or design the bounded practice while holding evaluation cases fixed.
- Diagnose at least two failure modes specific to thresholds.
- Decide where this chapter's mechanism belongs in a production architecture and what evidence justifies it.

!!! note "Enduring principle"
    Evaluation is executable requirements for uncertain behavior.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Requirement</li><li>Define expected output and failure slices</li><li>Freeze acceptance cases</li></ol>

## Core concepts

The concepts form a system, not a vocabulary list. Read each section below before attempting the practice exercise.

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

**Book scenario:** A high-impact assistant may pass average quality while failing a safety-critical user slice.

**Situation:** A high-impact assistant may pass average quality while failing a safety-critical user slice—executive dashboards look green.

**Baseline:** Ten happy-path demo prompts as "eval."

**Application:** Derive 30 cases from real workflow risks (access grants, PII, abstention), assign rubrics, slices, pass thresholds, explicit tolerances for critical failures (zero tolerance on privilege escalation).

**Test cases:** (1) Normal: FAQ with citation. (2) Boundary: partial policy coverage. (3) Adversarial: combined injection plus privilege request.

**Measurement:** Pass rate overall and on critical slice, failure taxonomy, threshold gate decision.

**Design question:** Which case would you promote to blocking gate despite small sample size?

## Follow the code

Run this short Python demonstration of **evaluation as requirements**. Identify the input, the decision or calculation, and the printed result.

```python
CHAPTER = "10.1"
print("chapter hook:", CHAPTER)
cases = [
    {"id": 1, "input": "reset password", "must": "link to policy"},
    {"id": 2, "input": "delete tenant", "must": "require approval"},
]
for case in cases:
    print(case["id"], case["must"])
print("---")
print("change one input above, predict output, re-run")
```

Predict the result before you run it. Change one input, then explain the resulting difference using the mechanism from the worked example.

For a longer implementation, run the [course code sample](../../code-samples/10-evaluation-slices.py). The release gate depends on both overall performance and perfect performance in the high-risk slice.

## Engineering practice

**Build:** Write a 30-case evaluation set from real workflow risks.

Work in three passes tailored to this chapter:

1. **Baseline:** Implement the task without task definitions and record quality, latency, and failure cases.
2. **Mechanism:** Add gold datasets while keeping inputs and evaluation fixed; note what changed in intermediate state.
3. **Judgment:** Compare outcomes on normal, boundary, and adversarial cases; document when evaluation as requirements earns its operational cost.

Capture assumptions, test cases, results, and one architecture decision record. A successful lab explains *why* behavior changed, not merely that the program ran.

**Section checkpoint**

Choose an error whose cost justifies a separate release criterion and define who labels it.

Compare your prediction with the chapter demonstration and explain which input changed the result. The [course notebook](../../assets/notebooks/10-evaluation-safety-and-governance.ipynb){ download } contains the runnable examples and a checked experiment. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

## Spec-driven habit

Every chapter lab pairs reading with **executable acceptance**. Before implementing book 10.1 — evaluation as requirements:

1. Draft cases in `test_lab.py` or `specs/lab-1001.yaml`.
2. Use [Cursor Plan/Agent](https://cursor.com/) with "read spec first, then minimal diff".
3. Or use [OpenSpec](https://openspec.dev/) `/opsx:propose` so requirements live in `openspec/` next to code.

→ [Spec-driven workflow guide](../../getting-started/spec-driven-workflow.md) · [Lab 10.1](../../labs/1001-evaluation-as-requirements.md)


## Architecture lens

For a production design in **Evaluation, Safety, and Governance**, make the following explicit for **evaluation as requirements**:

| Concern | Question to answer |
|---|---|
| **Ownership** | Which service owns task definitions versus downstream consumers of its output? |
| **Contract** | What typed inputs, outputs, errors, and version does the rubrics boundary expose? |
| **Evidence** | Which eval slices prove evaluation as requirements meets requirements before and after each release? |
| **Security** | What untrusted data crosses the thresholds boundary and how is it sanitized or authorized? |
| **Operations** | What is logged at this chapter's transition, what triggers retry or rollback, and what is cached? |
| **Economics** | Which resource—tokens, retrieval calls, GPU seconds, human review—dominates cost for this mechanism? |

## Failure clinic

**Diagnosis exercise:** How do slices differ from aggregate pass rates?

??? question "Diagnosis guidance"
    Slices isolate populations where harm concentrates.

Reproduce failures at the chapter boundary—do not debug only final output.

| Failure | Symptom | Likely cause | First response |
|---|---|---|---|
| **Baseline illusion** | The system looks fine on demo prompts but fails on the book scenario | Evaluation cases do not cover task definitions or gold datasets | Add the chapter's normal, boundary, and adversarial cases before tuning |
| **Mechanism mismatch** | Adding complexity does not improve the measured outcome | evaluation as requirements is applied at the wrong layer or without fixing inputs | Trace the lecture’s mechanism diagram and verify the transition this chapter owns |
| **Silent degradation** | Outputs remain fluent while decisions become wrong | Failure in thresholds without observability at that boundary | Log intermediate state, version config, and compare against the baseline |
| **Operational drift** | Quality changes after deploy though prompts are unchanged | Data, permissions, or upstream task definitions behavior shifted | Pin versions, inspect ingestion and policy filters, re-run slice evals |

Turn desired behavior into tasks, cases, metrics, rubrics, slices, thresholds, and explicit failure tolerances. When triaging, preserve authorized, minimized evidence and the model or index version. Keep raw content inside its approved access and retention policy.

## Evolution lens

- **Yesterday:** Manual playbooks, brittle rules, or single-pass models handled parts of evaluation as requirements without explicit task definitions.
- **Today:** Engineering teams implement evaluation as requirements as testable components with baselines, typed boundaries, and stage-specific evaluation.
- **Tomorrow:** Better automation may reduce toil, but thresholds and governance constraints will still require explicit design.
- **What survives:** Evaluation is executable requirements for uncertain behavior.

## Knowledge check

1. Why is evaluation executable requirements for uncertain behavior?
2. How do slices differ from aggregate pass rates?
3. What eval baseline uses demo prompts only?

??? question "Answer guidance"
    Q1: Tests encode must-hold behaviors with measurable pass/fail. Q2: Slices isolate populations where harm concentrates. Q3: Handful of cherry-picked successes.

## Mastery questions

??? tip "Model answers (proficient level)"
        1. **Explain task definitions without jargon and give a counterexample.**
       *Proficient answer:* task definitions specify input, expected output, constraints, and graders for eval cases. Counterexample: applying it when the task is fully deterministic and cheaper to hard-code.
    2. **Compare gold datasets with thresholds using quality, cost, latency, and risk.**
       *Proficient answer:* gold datasets hold authoritative labels or reference outputs for evaluation; thresholds are minimum acceptable metric values for release or routing decisions. Trade quality gains against operational and security cost on the chapter scenario.
    3. **Design a minimal experiment that tests the chapter's central claim.**
       *Proficient answer:* Fix a baseline and three cases (normal, boundary, adversarial). Add only the chapter mechanism, measure one task metric plus cost/latency, and pre-register what result would falsify the claim.
    4. **Identify which component should own validation, authorization, and observability.**
       *Proficient answer:* Validation belongs at the typed boundary after gold datasets; authorization before any side effect or retrieval of restricted data; observability at the transition evaluation as requirements introduces in the mechanism diagram.
    5. **State what would remain true if today's leading libraries and vendors disappeared.**
       *Proficient answer:* Evaluation is executable requirements for uncertain behavior.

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

[Course outline](index.md#course-outline){ .study-overview } · [Metrics and Human Judgment →](02-metrics-and-human-judgment.md)
{: .study-directions .study-directions--footer }
