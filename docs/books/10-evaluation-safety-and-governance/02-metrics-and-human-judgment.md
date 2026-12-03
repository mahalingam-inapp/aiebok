# 10.2 — Metrics and Human Judgment

<p class="study-position" data-course="10-evaluation-safety-and-governance" data-lecture="02-metrics-and-human-judgment.md">Requirements and judgment · Lecture 2 of 6</p>

[← Evaluation as Requirements](01-evaluation-as-requirements.md) · [Course outline](index.md#course-outline){ .study-overview } · [Evaluation by System Stage →](03-evaluation-by-system-stage.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Requirements and judgment**

    - [Evaluation as Requirements](01-evaluation-as-requirements.md)
    - **Metrics and Human Judgment** (current)

    **Stage evaluation and security**

    - [Evaluation by System Stage](03-evaluation-by-system-stage.md)
    - [Security of AI Systems](04-security-of-ai-systems.md)

    **Risk and governance**

    - [Responsible AI and Risk](05-responsible-ai-and-risk.md)
    - [Governance and Assurance](06-governance-and-assurance.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/10-evaluation-safety-and-governance.ipynb){ download } · Use the exercise under **Lecture 02**.

## Before you begin

- Test experience with model-backed systems, or Courses 05–09
- Statistics intuition
- Threat-model basics

## Why this chapter exists

Combine exact metrics, semantic similarity, pairwise comparison, human review, LLM judges, calibration, and uncertainty.

## Two reviewers read the same answer differently

One reviewer grades the policy conclusion, another grades clarity. Their mean scores agree and their individual ratings do not.

Write an observable rubric for each dimension and ask both reviewers to rate a small shared sample. Inspect disagreements and label cases independently before averaging.

!!! note "Enduring principle"
    Every metric encodes a theory of quality; validate that theory against real decisions.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Response and rubric</li><li>Collect scores and reviewer labels</li><li>Measure agreement</li></ol>

## Core concepts

### Deterministic Metrics

Deterministic metrics—exact match, F1 on spans, JSON validity—give reproducible scores without sampling variance. See the [Deterministic Metrics concept card](../../concepts/cards/deterministic-metrics.md).

**Example:** Schema validation pass rate is deterministic; helpfulness often is not.

**Evidence of understanding:** Prefer deterministic metrics for CI gates; use statistical metrics with confidence intervals for quality tracking.

### Human Evaluation

Human evaluation labels outputs quality when automation cannot capture nuance or safety. Design for rater training, agreement, and throughput. See the [Human Evaluation concept card](../../concepts/cards/human-evaluation.md).

**Example:** Lawyers label contract summaries for legal accuracy on 50 cases monthly.

**Evidence of understanding:** Track inter-rater agreement and adjudicate disagreements with gold committee.

### Llm Judges

LLM judges automate scoring using rubrics but must be calibrated against humans to avoid systematic bias. See the [Llm Judges concept card](../../concepts/cards/llm-judges.md).

**Example:** GPT-4 judge scores faithfulness correlated 0.85 with human labels after calibration.

**Evidence of understanding:** Sample 10% human audit of LLM judge scores each sprint; recalibrate if drift >5 points.

### Confidence Intervals

Confidence intervals quantify uncertainty in metric estimates from finite eval sets. Comparing models requires overlapping intervals or formal tests. See the [Confidence Intervals concept card](../../concepts/cards/confidence-intervals.md).

**Example:** Model A at 82% ± 3% versus Model B at 85% ± 4% may not be significantly different.

**Evidence of understanding:** Report 95% CI for primary metrics; require non-overlap for major release claims.

### Inter-Rater Agreement

Inter-rater agreement measures how consistently multiple human graders apply rubrics—Cohen's kappa, Krippendorff's alpha. See the [Inter-Rater Agreement concept card](../../concepts/cards/inter-rater-agreement.md).

**Example:** Low agreement on tone dimension means rubric needs refinement before scaling labeling.

**Evidence of understanding:** Compute kappa per rubric dimension; block scaling if below 0.6.

## Worked example

**Situation:** Automated metrics disagree with compliance reviewers on whether answers are "good enough."

**Baseline:** BLEU score on reference answers—misaligned with policy fidelity.

**Application:** Calibrate LLM judge against two human reviewers on 50 cases, measure inter-rater agreement, use pairwise comparisons for tie-breaks, report confidence intervals on pass rates.

**Test cases:** (1) Normal: all raters agree pass. (2) Boundary: judge-human disagreement. (3) Adversarial: judge favors fluent hallucination.

**Measurement:** Cohen's kappa judge-human, calibration drift over time, cost per human review hour.

**Design question:** When must human review override an automated judge pass?

## Worked walkthrough

### Explain a disagreement before averaging it away

Two reviewers independently grade four outputs. They agree on two, so the raw agreement is 50%. The statistic describes agreement on those four cases. It says little about the expected rate for a larger workload and does not identify which reviewer interpreted the rule correctly.

Read a disagreement with the source and the rubric in front of you. Suppose one reviewer accepts a response with a correct deadline and no required approval condition. If that omission changes what the recipient may do, revise the rubric to make both items explicit. Double-rank fresh examples after the revision to see whether the criterion helped.

A model-based judge may help score many outputs after validation against human judgments. Keep critical checks deterministic where possible, and record uncertainty over paired cases when comparing candidates. A confidence interval measures sampling uncertainty under assumptions and cannot repair a consistently wrong rubric.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
human = [1, 0, 1, 1]
judge = [1, 1, 1, 0]
agree = sum(h == j for h, j in zip(human, judge)) / len(human)
print({"agreement": round(agree, 2)})
```

## Engineering practice

Apply a small rubric to four paired reviews. Calculate raw agreement and write one clarified rule that resolves an actual disagreement.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/10-evaluation-safety-and-governance.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 10.2](../../labs/1002-metrics-and-human-judgment.md) for the local commands and test scaffold.

## Knowledge check

1. Two reviewers agree on two out of four independent ratings. What raw agreement should you report?
2. Does that alone tell you their labels are correct?
3. What would you do before using the rubric as a release gate?

??? question "Answer guidance"
    1. 50%. Report the sample size.
    2. No. Both may interpret the rule incorrectly, and raw agreement depends on label frequency.
    3. Resolve disagreements against reference evidence, revise the rubric, and retest on fresh cases.

## Failure clinic

**Diagnosis exercise:** Does that alone tell you their labels are correct?

??? question "Diagnosis guidance"
    No. Both may interpret the rule incorrectly, and raw agreement depends on label frequency.

## Evidence and further study

- NIST AI Risk Management Framework
- OWASP guidance for LLM applications
- Task-specific evaluation research

## Continue

[← Evaluation as Requirements](01-evaluation-as-requirements.md) · [Course outline](index.md#course-outline){ .study-overview } · [Evaluation by System Stage →](03-evaluation-by-system-stage.md)
{: .study-directions .study-directions--footer }
