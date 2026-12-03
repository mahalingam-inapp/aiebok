# 9.6 — Experiments, Adoption, and Value

<p class="study-position" data-course="09-ai-software-and-product-engineering" data-lecture="06-experiments-adoption-and-value.md">Experience and value · Lecture 6 of 6</p>

[← Human-Centered AI UX](05-human-centered-ai-ux.md) · [Course outline](index.md#course-outline){ .study-overview } · [Course project →](index.md#course-project)
{: .study-directions }

??? note "Jump to a lecture"

    **Discovery and specifications**

    - [Discovering the Right Problem](01-discovering-the-right-problem.md)
    - [Specification-Driven Development](02-specification-driven-development.md)

    **Development and testing**

    - [AI-Native Development Workflow](03-ai-native-development-workflow.md)
    - [Testing AI Systems](04-testing-ai-systems.md)

    **Experience and value**

    - [Human-Centered AI UX](05-human-centered-ai-ux.md)
    - **Experiments, Adoption, and Value** (current)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/09-ai-software-and-product-engineering.ipynb){ download } · Use the exercise under **Lecture 06**.

## Before you begin

- Courses 05–08 or equivalent experience
- Software testing
- Product discovery basics

## Why this chapter exists

Measure task success, time, correction effort, retention, adoption, cost, risk, and ROI through staged experiments.

## Publish the denominator

The team reports 30 assistant-generated changes. Twenty were abandoned or rewritten after review. Nadia wants to know whether total effort changed.

Include failed attempts and rework in the comparison. Use realistic tasks that cover experience levels and task sizes, then measure accepted changes per reviewer hour and defects discovered after merge.

!!! note "Enduring principle"
    A technically impressive feature is not successful until it improves a valued workflow.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Eligible cohort</li><li>Observe verified use and effort</li><li>Decide whether to expand</li></ol>

## Core concepts

### A/B Testing

A/B testing compares product variants on live users with ethical guardrails and pre-registered metrics. See the [A/B Testing concept card](../../concepts/cards/a-b-testing.md).

**Example:** Test copilot placement in workflow A versus B measuring task completion time.

**Evidence of understanding:** Pre-register sample size, primary metric, and stop rules; monitor guardrails.

### Task Success

Task success measures whether users completed their intended job with acceptable quality—not click-through on AI features. See the [Task Success concept card](../../concepts/cards/task-success.md).

**Example:** User submitted correct expense report without support contact counts as success.

**Evidence of understanding:** Define success per job; sample sessions and label pass/fail weekly.

### Adoption

Adoption tracks who uses the feature, how often, and whether usage persists after novelty fades. See the [Adoption concept card](../../concepts/cards/adoption.md).

**Example:** 80% weekly active support agents using suggest-reply after 60 days indicates adoption.

**Evidence of understanding:** Plot cohort retention curve at 7, 30, and 90 days post-launch.

### ROI

ROI compares value gained—time saved, revenue, deflected tickets—to total cost—build, inference, review, incidents. See the [ROI concept card](../../concepts/cards/roi.md).

**Example:** Saving 500 agent-hours/month at $40/hr must exceed inference plus maintenance cost.

**Evidence of understanding:** Document ROI calculation assumptions and revisit quarterly with actuals.

### Build Versus Buy

Build versus buy weighs custom AI development against vendor APIs and platforms on control, cost, and time-to-value. See the [Build Versus Buy concept card](../../concepts/cards/build-versus-buy.md).

**Example:** Buy GPT-4 API for prototype; build fine-tuned model when volume makes unit economics favorable.

**Evidence of understanding:** ADR comparing three-year TCO and risk for build versus buy options.

## Worked example

**Situation:** Leadership asks whether the onboarding assistant improved time-to-productive or merely added AI chrome.

**Baseline:** Launch to 100% users with no measurement plan.

**Application:** Design staged rollout with guardrails, A/B on task success and correction effort, track cost per successful onboarding, define stop thresholds for harm metrics.

**Test cases:** (1) Normal: stable improvement in pilot. (2) Boundary: metric improves for US not EU slice. (3) Adversarial: users skip steps faster by ignoring warnings—false time gain.

**Measurement:** Task success, correction rate, retention, $/success, incident count vs control.

**Design question:** Which metric would stop rollout despite positive average time savings?

## Worked walkthrough

### Count the work moved to another person

A pilot reports 15% time savings. Before comparing with the old workflow, determine which work the clock includes. Verification, corrections, and handoffs may move from the requester to a reviewer. Count all required work for both approaches and keep the completed-task definition the same.

The fixture blocks a candidate with a 2% missed-approval rate against a 1% maximum, and it also observes a regression for the pilot group. A time gain does not satisfy those conditions. The next decision is to investigate which cases failed, then replay the repaired workflow before expanding the cohort.

Measure adoption among eligible users, not just sign-ins. Ask how often they finish a verified task and whether the use persists. Before deciding to build or buy, compare changes in work and risk alongside integration, support, and exit costs.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
def release(metrics):
    reasons = []
    if metrics["missed_approval_rate"] > 0.01:
        reasons.append("approval errors")
    if metrics["pilot_group_success_delta"] < 0:
        reasons.append("pilot group regressed")
    return {"blocked": bool(reasons), "reasons": reasons}

candidate = {"time_saved": 0.15, "missed_approval_rate": 0.02,
             "pilot_group_success_delta": -0.05}
assert release(candidate)["blocked"]
assert not release({**candidate, "missed_approval_rate": 0, "pilot_group_success_delta": 0})["blocked"]
print(release(candidate))
```

## Engineering practice

Begin with 15% time savings. Run the release gate with one clean result and one with a missed approval rate above the allowed limit. Record the decision and explain whether your time estimate includes review.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/09-ai-software-and-product-engineering.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 9.6](../../labs/0906-experiments-adoption-and-value.md) for the local commands and test scaffold.

## Knowledge check

1. Median task time falls but missed approvals rise. Does the pilot meet a no-missed-approvals guardrail?
2. What comparison exposes whether review time simply moved to a different team?
3. Which result would support a limited expansion?

??? question "Answer guidance"
    1. No. The guardrail blocks expansion.
    2. Include verification, rework, and handoff time for all participating roles.
    3. Show verified gains within the tested workload while every required guardrail passes.

## Failure clinic

**Diagnosis exercise:** What comparison exposes whether review time simply moved to a different team?

??? question "Diagnosis guidance"
    Include verification, rework, and handoff time for all participating roles.

## Evidence and further study

- Repository contribution and test documentation
- Architecture Decision Record guidance and product experiment literature

## Continue

[← Human-Centered AI UX](05-human-centered-ai-ux.md) · [Course outline](index.md#course-outline){ .study-overview } · [Course project →](index.md#course-project)
{: .study-directions .study-directions--footer }
