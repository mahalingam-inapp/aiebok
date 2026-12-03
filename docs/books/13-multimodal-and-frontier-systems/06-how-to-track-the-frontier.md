# 13.6 — How to Track the Frontier

<p class="study-position" data-course="13-multimodal-and-frontier-systems" data-lecture="06-how-to-track-the-frontier.md">Emerging systems and evidence · Lecture 6 of 6</p>

[← Long Context, World Models, and Continual Learning](05-long-context-world-models-and-continual-learning.md) · [Course outline](index.md#course-outline){ .study-overview } · [Course project →](index.md#course-project)
{: .study-directions }

??? note "Jump to a lecture"

    **Documents, vision, and audio**

    - [Vision and Document Intelligence](01-vision-and-document-intelligence.md)
    - [Speech and Audio](02-speech-and-audio.md)

    **Generative media and bounded action**

    - [Image and Video Generation](03-image-and-video-generation.md)
    - [Computer Use and Embodied Action](04-computer-use-and-embodied-action.md)

    **Emerging systems and evidence**

    - [Long Context, World Models, and Continual Learning](05-long-context-world-models-and-continual-learning.md)
    - **How to Track the Frontier** (current)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/13-multimodal-and-frontier-systems.ipynb){ download } · Use the exercise under **Lecture 06**.

## Before you begin

- Courses 03–12 as relevant, or equivalent experience
- Evidence-oriented research reading
- Risk awareness

## Why this chapter exists

Develop research literacy, evidence hierarchies, reproduction habits, forecasting, and a review cadence for a fast-moving field.

## A frontier benchmark can miss the archive

A new model wins a public image benchmark and fails on faded handwritten entries from one exhibit. Elise needs a decision for that collection.

Add a small labeled set from the actual archive with a process for checking errors and coverage. Record format, model version, and what reviewers had to correct before deciding which workflow to deploy.

!!! note "Enduring principle"
    The durable skill is evaluating claims and mapping new mechanisms to established principles.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Technology claim</li><li>Identify measurement conditions</li><li>Reproduce a useful slice before adoption</li></ol>

## Core concepts

### Primary Sources

Primary sources are original papers, specs, and official docs—not summaries or hype threads—for technical claims. See the [Primary Sources concept card](../../concepts/cards/primary-sources.md).

**Example:** Read Attention Is All You Need for architecture claims, not a blog recap.

**Evidence of understanding:** Every frontier assessment cites primary source DOI or spec version.

### Benchmarks

Benchmarks standardize task comparisons—MMLU, HumanEval, BEIR—but may not reflect your production distribution. See the [Benchmarks concept card](../../concepts/cards/benchmarks.md).

**Example:** High MMLU does not guarantee payroll policy QA performance.

**Evidence of understanding:** Reproduce one benchmark subset plus in-domain eval before vendor selection.

### Ablations

Ablations remove components to measure contribution—essential for judging which mechanism drives reported gains. See the [Ablations concept card](../../concepts/cards/ablations.md).

**Example:** Paper claims graph RAG helps; ablation removing graph should show drop if claim holds.

**Evidence of understanding:** Require ablation table or run own component removal on reproduction attempt.

### Reproduction

Reproduction reruns experiments with disclosed details to verify claims before betting architecture on results. See the [Reproduction concept card](../../concepts/cards/reproduction.md).

**Example:** Reproduce reported recall gain within 2 points using authors' config or document differences.

**Evidence of understanding:** Publish internal reproduction note with confidence level and blocking gaps.

### Technology Forecasting

Technology forecasting estimates when emerging capabilities become production-ready using evidence tiers and uncertainty bounds. See the [Technology Forecasting concept card](../../concepts/cards/technology-forecasting.md).

**Example:** Estimate computer-use reliability for your UI stack as low/med/high with dated reassessment.

**Evidence of understanding:** Quarterly frontier review updates confidence levels with new reproductions, not headlines.

## Worked example

**Situation:** Leadership overwhelmed by weekly AI announcements; needs durable process to assess claims affecting onboarding roadmap.

**Baseline:** Adopt every trending technique immediately.

**Application:** Write one-page frontier assessment: primary source, benchmark limits, ablations, reproduction plan, confidence level, mapping to book principles, review cadence.

**Test cases:** (1) Normal: peer-reviewed reproducible result. (2) Boundary: strong benchmark, weak real-world slice. (3) Adversarial: vendor-funded eval with hidden prompt tuning.

**Measurement:** Time to produce assessment, prediction accuracy of adopted vs deferred choices at 6 months.

**Design question:** What confidence level triggers a paid pilot versus continued monitoring?

## Worked walkthrough

### Turn a headline into an experiment someone can repeat

A vendor says its framework is twice as fast. Ask what was measured: successful completions per second, time to first token, or something else. Record the baseline, model version, hardware, input and output lengths, concurrency, and how failed requests count. Without those details the claim cannot be reproduced.

Run the candidate and baseline on the same workload. To understand the result, disable or replace one component while keeping the remaining conditions fixed. That ablation estimates the component's effect in this setup. A speed gain may disappear for another request mix or after including verifier calls.

Publish enough steps and measurements for another person to rerun the comparison. If results differ, report the difference and the plausible setup differences. Decide which claims warrant further work using the strength and relevance of evidence, rather than treating either a demo or a failed replication as conclusive.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
assessment = {
    "claim": "new agent framework 2x faster",
    "evidence": "vendor blog",
    "reproduced": False,
    "confidence": "low",
}
action = "monitor" if assessment["confidence"] == "low" else "pilot"
print({"action": action, **assessment})
```

## Engineering practice

Choose a measurable claim, define a matched baseline, and record what would falsify it. Run a local comparison or mark your plan as awaiting measurement.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/13-multimodal-and-frontier-systems.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 13.6](../../labs/1306-how-to-track-the-frontier.md) for the local commands and test scaffold.

## Knowledge check

1. A vendor claims a framework is twice as fast. What test condition is missing?
2. What would a component ablation reveal?
3. What should your reproduction report if the result does not repeat?

??? question "Answer guidance"
    1. Define the baseline, hardware, workload, concurrency, and what interval was timed.
    2. It estimates the contribution of one changed component under fixed conditions.
    3. Show your configuration, measured difference, and remaining setup differences that could explain it.

## Failure clinic

**Diagnosis exercise:** What would a component ablation reveal?

??? question "Diagnosis guidance"
    It estimates the contribution of one changed component under fixed conditions.

## Evidence and further study

- Primary papers for the selected modality or frontier claim
- Model and dataset cards for every reproduced system

## Continue

[← Long Context, World Models, and Continual Learning](05-long-context-world-models-and-continual-learning.md) · [Course outline](index.md#course-outline){ .study-overview } · [Course project →](index.md#course-project)
{: .study-directions .study-directions--footer }
