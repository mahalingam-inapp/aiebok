# 10.5 — Responsible AI and Risk

<p class="study-position" data-course="10-evaluation-safety-and-governance" data-lecture="05-responsible-ai-and-risk.md">Risk and governance · Lecture 5 of 6</p>

[← Security of AI Systems](04-security-of-ai-systems.md) · [Course outline](index.md#course-outline){ .study-overview } · [Governance and Assurance →](06-governance-and-assurance.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Requirements and judgment**

    - [Evaluation as Requirements](01-evaluation-as-requirements.md)
    - [Metrics and Human Judgment](02-metrics-and-human-judgment.md)

    **Stage evaluation and security**

    - [Evaluation by System Stage](03-evaluation-by-system-stage.md)
    - [Security of AI Systems](04-security-of-ai-systems.md)

    **Risk and governance**

    - **Responsible AI and Risk** (current)
    - [Governance and Assurance](06-governance-and-assurance.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/10-evaluation-safety-and-governance.ipynb){ download } · Use the exercise under **Lecture 05**.

## Before you begin

- Test experience with model-backed systems, or Courses 05–09
- Statistics intuition
- Threat-model basics

## Why this chapter exists

Assess bias, privacy, transparency, human impact, misuse, accessibility, high-impact decisions, and safe failure.

## Measure who has to fix the misses

Two customer groups see the same response rate, but one group must contact support more often to resolve wrong answers. The extra work does not appear in the model score.

Track errors and correction burden per slice. Include an escalation route, collect representative cases, and assign ownership for decisions that a person can appeal.

!!! note "Enduring principle"
    Responsible AI is a lifecycle of decisions and evidence, not a one-time checklist.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Affected groups and outcomes</li><li>Compare risks by slice</li><li>Assign mitigation ownership</li></ol>

## Core concepts

### Fairness

Fairness examines disparate performance or harm across demographic or regional groups. Legal and ethical requirements vary by jurisdiction and use case. See the [Fairness concept card](../../concepts/cards/fairness.md).

**Example:** Loan model approval rate disparity across groups triggers review even if aggregate AUC is high.

**Evidence of understanding:** Evaluate primary metric and error rates per protected slice; document mitigation plan.

### Privacy

Privacy limits collection, retention, and exposure of personal data in training, logs, and outputs. GDPR and similar laws define user rights. See the [Privacy concept card](../../concepts/cards/privacy.md).

**Example:** Support logs must redact credit card numbers; retention capped at 90 days.

**Evidence of understanding:** Run PII scanner on logs and outputs; zero high-severity findings before release.

### Transparency

Transparency discloses when users interact with AI, what data is used, and system limitations. It supports informed consent and trust. See the [Transparency concept card](../../concepts/cards/transparency.md).

**Example:** Chat banner states AI-generated; citations show source documents.

**Evidence of understanding:** Audit UX copy and logs for required disclosures per policy checklist.

### Human Oversight

Human oversight defines when and how people supervise agents—monitoring dashboards, escalation queues, kill switches. It scales only with clear triggers. See the [Human Oversight concept card](../../concepts/cards/human-oversight.md).

**Example:** Escalate to human when confidence < 0.7 or spend > $1 on a single task.

**Evidence of understanding:** Track escalation rate, human resolution time, and override frequency weekly.

### Impact Assessment

Impact assessment evaluates consequences of deploying AI on people, rights, and society before high-risk launch. See the [Impact Assessment concept card](../../concepts/cards/impact-assessment.md).

**Example:** Automated hiring tool requires assessment of bias, appeal process, and human override.

**Evidence of understanding:** Complete assessment template with sign-offs from legal, security, and product.

## Worked example

**Situation:** Assistant used for performance review summaries; HR worries about bias and privacy.

**Baseline:** Ship feature with generic "be fair" prompt line.

**Application:** Conduct impact assessment: affected populations, data minimization, transparency, human oversight for consequential outputs, accessibility, misuse scenarios, monitoring plan.

**Test cases:** (1) Normal: voluntary feedback summary. (2) Boundary: manager-only sensitive note. (3) Adversarial: inferring protected attributes from writing style.

**Measurement:** Bias slice metrics, privacy incident count, oversight compliance rate.

**Design question:** Which use case moves this feature into human-in-the-loop mandatory review?

## Worked walkthrough

### Give the affected person a way to correct a consequential result

Checking grammar for a private draft has a different impact from recommending a person for promotion. A wrong recommendation may affect an opportunity. Identify which evidence and rules produced it, who can verify those inputs, and what the affected person can do if the record is wrong.

Metrics depend on the impact under study. A comparison of error rates by group should use labeled cases, account for coverage, and state which kinds of errors have consequences. Removing group fields does not guarantee equitable outcomes because other variables can carry related information. Use data appropriate to the task and policy.

Assign a reviewer with the evidence and authority to stop or correct the outcome. Include a route for contesting decisions and record how long reviews take. If the affected population or decision changes, repeat the assessment using examples drawn from that new use.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
use_cases = [
    {"name": "grammar fix", "impact": "low"},
    {"name": "promotion recommendation", "impact": "high"},
]
for uc in use_cases:
    hitl = uc["impact"] == "high"
    print(uc["name"], "human_review:", hitl)
```

## Engineering practice

Compare grammar assistance and a promotion recommendation. Name the affected person, what an erroneous output would change, and a way for someone to correct the evidence.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/10-evaluation-safety-and-governance.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 10.5](../../labs/1005-responsible-ai-and-risk.md) for the local commands and test scaffold.

## Knowledge check

1. Why do a grammar correction and a promotion recommendation need different review?
2. What should a reviewer have to contest a consequential recommendation?
3. What change warrants repeating the risk evaluation?

??? question "Answer guidance"
    1. The recommendation can affect a person's opportunities and needs stronger review.
    2. The source evidence, policy, ability to correct factual errors, and a clear escalation route.
    3. Reevaluate when the affected population, decision use, or inputs change materially.

## Failure clinic

**Diagnosis exercise:** What should a reviewer have to contest a consequential recommendation?

??? question "Diagnosis guidance"
    The source evidence, policy, ability to correct factual errors, and a clear escalation route.

## Evidence and further study

- NIST AI Risk Management Framework
- OWASP guidance for LLM applications
- Task-specific evaluation research

## Continue

[← Security of AI Systems](04-security-of-ai-systems.md) · [Course outline](index.md#course-outline){ .study-overview } · [Governance and Assurance →](06-governance-and-assurance.md)
{: .study-directions .study-directions--footer }
