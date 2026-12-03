# 9.1 — Discovering the Right Problem

<p class="study-position" data-course="09-ai-software-and-product-engineering" data-lecture="01-discovering-the-right-problem.md">Discovery and specifications · Lecture 1 of 6</p>

[Course outline](index.md#course-outline){ .study-overview } · [Specification-Driven Development →](02-specification-driven-development.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Discovery and specifications**

    - **Discovering the Right Problem** (current)
    - [Specification-Driven Development](02-specification-driven-development.md)

    **Development and testing**

    - [AI-Native Development Workflow](03-ai-native-development-workflow.md)
    - [Testing AI Systems](04-testing-ai-systems.md)

    **Experience and value**

    - [Human-Centered AI UX](05-human-centered-ai-ux.md)
    - [Experiments, Adoption, and Value](06-experiments-adoption-and-value.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/09-ai-software-and-product-engineering.ipynb){ download } · Use the exercise under **Lecture 01**.

## Before you begin

- Courses 05–08 or equivalent experience
- Software testing
- Product discovery basics

## Why this chapter exists

Identify user jobs, workflow constraints, baseline performance, capability fit, failure cost, and measurable value before building.

## Follow the wait through the whole workflow

A developer can draft a change in ten minutes, yet code sits three days awaiting a domain reviewer. More drafts make the queue worse.

Observe elapsed time from request to accepted change. If the constraint is review capacity, reduce diff size or automate evidence collection before paying to increase code output.

!!! note "Enduring principle"
    Optimize the human outcome, not the amount of AI in the product.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>User workflow and friction</li><li>Define measurable improvement</li><li>Test a scoped pilot</li></ol>

## Core concepts

### User Research

User research observes real workflows, pain points, and workarounds before proposing AI features. It prevents building impressive demos nobody needs. See the [User Research concept card](../../concepts/cards/user-research.md).

**Example:** Watching support agents copy-paste from three systems reveals integration beats summarization.

**Evidence of understanding:** Document five observed user sessions and map pains to non-AI and AI options.

### Jobs-To-Be-Done

Jobs-to-be-done frames what users hire a product to accomplish, not which technology it uses. AI fits when it improves the job outcome measurably. See the [Jobs-To-Be-Done concept card](../../concepts/cards/jobs-to-be-done.md).

**Example:** Users hire expense tool to 'get reimbursed fast', not to 'chat with AI'.

**Evidence of understanding:** Write job statement and success metric independent of model choice.

### Baseline Workflow

Baseline workflow documents how users solve the task today—time, errors, tools—before AI intervention. Improvement requires beating this baseline. See the [Baseline Workflow concept card](../../concepts/cards/baseline-workflow.md).

**Example:** Manual ticket tagging takes 45s each; AI must beat accuracy and time with correction cost included.

**Evidence of understanding:** Measure baseline task time and error rate on ten representative sessions.

### Feasibility

Feasibility assesses whether data, latency, risk, and model capability can meet requirements—not whether a demo works once. See the [Feasibility concept card](../../concepts/cards/feasibility.md).

**Example:** If no labeled data exists and mistakes cost $10k, feasibility may be low despite flashy prototype.

**Evidence of understanding:** List top three feasibility risks with mitigation or kill criteria.

### Success Metrics

Success metrics tie releases to user-valued outcomes—task success, time saved, revenue—not model perplexity alone. See the [Success Metrics concept card](../../concepts/cards/success-metrics.md).

**Example:** Deflect 20% of L1 tickets without increasing reopen rate defines success for support bot.

**Evidence of understanding:** Pre-register primary and guardrail metrics before launch with target deltas.

## Worked example

**Situation:** A product team must convert a vague AI feature request into testable release evidence. Sales promised "AI onboarding assistant" without defining success.

**Baseline:** Build chat UI immediately—demo impresses but no measurable workflow improvement.

**Application:** Write problem brief: user job, current baseline workflow, failure costs, non-AI alternative, capability fit, success metrics (time-to-productive, error rate).

**Test cases:** (1) Normal: new hire with complete data. (2) Boundary: hire lacking manager assignment. (3) Adversarial: success metric gameable by skipping compliance steps.

**Measurement:** Baseline workflow timing study n≥20, projected ROI with confidence range, feasibility red flags.

**Design question:** What non-AI alternative would you ship if models were unavailable?

## Worked walkthrough

### Find the step that actually delays a new hire

An onboarding team reports a median wait of 6.5 hours. Follow a few real or simulated episodes from request to verified access. Ask when work actually waited and which role could act next. If minutes are lost interpreting requests, a drafting assistant might help. If most delay comes from awaiting a mandatory reviewer, changing the draft alone will not remove that wait.

Describe the job in the user's terms: get the approved access needed to start work. Draw the current workflow with its approvals and failures. Compare a checklist, a search tool, and an assistant against that shared baseline. Measure elapsed time, reviewer effort, and missing checks.

Keep one case that should fail even if a prototype is fast. For example, an unverified request must not provision access. A pilot that skips validation may save time and still fail the outcome the team needs.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
brief = {
    "job": "get employee productive day 1",
    "baseline_hours": 6.5,
    "failure_cost": "compliance breach",
    "non_ai": "checklist app with human verifier",
}
print(brief)
```

## Engineering practice

Draw the existing onboarding process and identify where the delay occurs. Compare a checklist and an assistant using time to verified access and missed approvals.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/09-ai-software-and-product-engineering.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 9.1](../../labs/0901-discovering-the-right-problem.md) for the local commands and test scaffold.

## Knowledge check

1. New hires wait 6.5 hours for onboarding. What else do you need to establish before building?
2. What would you measure for a checklist with a human verifier?
3. What guardrail distinguishes faster onboarding from missing checks?

??? question "Answer guidance"
    1. Identify the delayed step, who owns it, and what causes the wait.
    2. Time to productive access, including the verifier's work.
    3. Count required approvals or provisioning checks that are missing at completion.

## Failure clinic

**Diagnosis exercise:** What would you measure for a checklist with a human verifier?

??? question "Diagnosis guidance"
    Time to productive access, including the verifier's work.

## Evidence and further study

- Repository contribution and test documentation
- Architecture Decision Record guidance and product experiment literature

## Continue

[Course outline](index.md#course-outline){ .study-overview } · [Specification-Driven Development →](02-specification-driven-development.md)
{: .study-directions .study-directions--footer }
