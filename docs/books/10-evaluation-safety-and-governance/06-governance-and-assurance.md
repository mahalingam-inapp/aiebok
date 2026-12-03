# 10.6 — Governance and Assurance

<p class="study-position" data-course="10-evaluation-safety-and-governance" data-lecture="06-governance-and-assurance.md">Risk and governance · Lecture 6 of 6</p>

[← Responsible AI and Risk](05-responsible-ai-and-risk.md) · [Course outline](index.md#course-outline){ .study-overview } · [Course project →](index.md#course-project)
{: .study-directions }

??? note "Jump to a lecture"

    **Requirements and judgment**

    - [Evaluation as Requirements](01-evaluation-as-requirements.md)
    - [Metrics and Human Judgment](02-metrics-and-human-judgment.md)

    **Stage evaluation and security**

    - [Evaluation by System Stage](03-evaluation-by-system-stage.md)
    - [Security of AI Systems](04-security-of-ai-systems.md)

    **Risk and governance**

    - [Responsible AI and Risk](05-responsible-ai-and-risk.md)
    - **Governance and Assurance** (current)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/10-evaluation-safety-and-governance.ipynb){ download } · Use the exercise under **Lecture 06**.

## Before you begin

- Test experience with model-backed systems, or Courses 05–09
- Statistics intuition
- Threat-model basics

## Why this chapter exists

Define ownership, inventory, risk tiers, policies, approvals, audit evidence, incidents, exceptions, vendor review, and retirement.

## What would the reviewer need six months later?

The launch meeting authorizes a limited trial. A new manager cannot find which version was approved or which failures would require a pause.

Store the version, evidence, decision owner, allowed scope, and rollback conditions together. This is the record people need to investigate an outcome after the original reviewers have moved on.

!!! note "Enduring principle"
    Governance should make safe delivery easier by clarifying authority, evidence, and escalation.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Versioned changes and controls</li><li>Collect auditable evidence</li><li>Approve or hold</li></ol>

## Core concepts

### Ai Inventory

AI inventory catalogs models, datasets, prompts, and features with owners, risk tier, and dependencies. You cannot govern what you cannot find. See the [Ai Inventory concept card](../../concepts/cards/ai-inventory.md).

**Example:** Registry lists prod chatbot v3, embedding model e5-v2, fine-tune data v1.4 with owners.

**Evidence of understanding:** Quarterly audit: every production AI surface appears in inventory with current owner.

### Risk Tiers

Risk tiers classify AI systems by potential harm—low, medium, high—driving eval depth, approval path, and monitoring. See the [Risk Tiers concept card](../../concepts/cards/risk-tiers.md).

**Example:** Internal summarization is tier 1; automated credit decision is tier 3 with full gate package.

**Evidence of understanding:** Assign tier per system; verify tier-3 systems have required controls before deploy.

### Model Cards

Model cards document intended use, training data, limitations, metrics, and ethical considerations for a model version. See the [Model Cards concept card](../../concepts/cards/model-cards.md).

**Example:** Card states model not for legal advice; lists languages supported and known failure modes.

**Evidence of understanding:** Publish model card link in registry for every production model version.

### Audit Evidence

Audit evidence collects eval reports, approvals, change logs, and incident records demonstrating controlled AI delivery. See the [Audit Evidence concept card](../../concepts/cards/audit-evidence.md).

**Example:** Release ticket links eval v47 pass, security review, and canary metrics.

**Evidence of understanding:** Auditor can trace any prod model version to eval artifact and approver within 15 minutes.

### Incident Response

Incident response defines detect, triage, mitigate, communicate, and postmortem for AI failures—hallucination harm, data leak, outage. See the [Incident Response concept card](../../concepts/cards/incident-response.md).

**Example:** Kill switch disables feature flag within 5 minutes of P0 safety incident.

**Evidence of understanding:** Run tabletop exercise quarterly; measure time to mitigation in drill.

## Worked example

**Situation:** Company scales to 40 AI features; audits ask who owns risk acceptance for the onboarding assistant.

**Baseline:** Each team self-certifies with inconsistent evidence.

**Application:** Create lightweight governance model: AI inventory, risk tiers, required artifacts by tier, approval paths, incident process, vendor review, retirement criteria.

**Test cases:** (1) Normal: low-risk internal summarizer. (2) Boundary: medium-risk customer-facing bot. (3) Adversarial: shadow IT model deployed without inventory entry.

**Measurement:** Inventory coverage %, audit finding count, mean approval cycle time.

**Design question:** What artifact distinguishes tier-2 from tier-1 without bureaucratic overload?

## Worked walkthrough

### Build a release packet another reviewer can reconstruct

A team asks to release a policy assistant. The fixture's higher risk tier requires a model card, an evaluation report, and a rollback plan. An absent rollback plan is an incomplete packet even when the benchmark passes. Record who may approve the release and who owns the recovery decision.

An inventory entry points to the exact model, prompt, adapters, evidence sources, and approved scope. Store the decisions and the versions reviewed with those references. When a provider update or a permission change affects behavior, the record makes it possible to identify which approvals and evaluations have to be repeated.

Replay a known problem after restoring the previous revision, and confirm a routine path still works. A recovery document listing tools and names is useful only when operators also know how to execute and verify the procedure.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
tiers = {1: ["model card"], 2: ["model card", "eval report", "rollback plan"]}
feature = "onboarding assistant"
tier = 2
print({"required": tiers[tier]})
```

## Engineering practice

Make a release record for a fictional revision. Remove the rollback plan from the evidence packet, then state who can review it and what the missing plan must prove.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/10-evaluation-safety-and-governance.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 10.6](../../labs/1006-governance-and-assurance.md) for the local commands and test scaffold.

## Knowledge check

1. A release packet has a model card and an evaluation report but no rollback plan. Does it meet the example rule?
2. Why retain the model and configuration revisions with the approval?
3. What should a reviewer document when declining approval?

??? question "Answer guidance"
    1. No. All three items are required in the fixture.
    2. They identify the exact behavior reviewed and provide an audit trail.
    3. Name the missing evidence, accountable owner, and conditions for another review.

## Failure clinic

**Diagnosis exercise:** Why retain the model and configuration revisions with the approval?

??? question "Diagnosis guidance"
    They identify the exact behavior reviewed and provide an audit trail.

## Evidence and further study

- NIST AI Risk Management Framework
- OWASP guidance for LLM applications
- Task-specific evaluation research

## Continue

[← Responsible AI and Risk](05-responsible-ai-and-risk.md) · [Course outline](index.md#course-outline){ .study-overview } · [Course project →](index.md#course-project)
{: .study-directions .study-directions--footer }
