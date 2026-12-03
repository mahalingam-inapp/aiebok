# 11.6 — LLMOps

<p class="study-position" data-course="11-training-serving-and-ai-operations" data-lecture="06-llmops.md">Deployment and operations · Lecture 6 of 6</p>

[← Deployment and Routing](05-deployment-and-routing.md) · [Course outline](index.md#course-outline){ .study-overview } · [Course project →](index.md#course-project)
{: .study-directions }

??? note "Jump to a lecture"

    **Model adaptation and post-training**

    - [Choosing Adaptation](01-choosing-adaptation.md)
    - [Post-Training Methods](02-post-training-methods.md)

    **Datasets and inference infrastructure**

    - [Dataset Engineering](03-dataset-engineering.md)
    - [Inference Infrastructure](04-inference-infrastructure.md)

    **Deployment and operations**

    - [Deployment and Routing](05-deployment-and-routing.md)
    - **LLMOps** (current)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/11-training-serving-and-ai-operations.ipynb){ download } · Use the exercise under **Lecture 06**.

## Before you begin

- Courses 02, 04, and 10 or equivalent experience
- Containers and APIs
- Performance measurement

## Why this chapter exists

Version prompts, models, data, and evals; trace requests; monitor quality and cost; canary, roll back, and respond to incidents.

## Ask where the regression entered the pipeline

Operations sees fewer correct citations after a release. The checkpoints, quantization, and document index were all updated together.

Record all relevant versions and change them separately where possible. Compare slices and retrieve-stage evidence before restoring the right artifact or rerouting to the prior configuration.

!!! note "Enduring principle"
    Every production change needs evidence, observability, and a reversible release path.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Model and prompt versions</li><li>Monitor traces and slices</li><li>Roll back on a failed gate</li></ol>

## Core concepts

### Tracing

Tracing records spans for retrieval, model calls, tools, and validation with correlation IDs across services. See the [Tracing concept card](../../concepts/cards/tracing.md).

**Example:** OpenTelemetry trace shows 400ms in reranker, 1.2s in LLM for slow request diagnosis.

**Evidence of understanding:** Sample traces link 100% of P0 incidents to span breakdown within five minutes.

### Versioning

Versioning tracks prompts, models, indexes, and eval suites so changes are attributable and reversible. See the [Versioning concept card](../../concepts/cards/versioning.md).

**Example:** Prod trace includes prompt v3.1, model llama-3-8b-q4, index 2024-06-01.

**Evidence of understanding:** Rollback drill: revert one version dimension and restore prior metric within one hour.

### Continuous Evaluation

Continuous evaluation runs production or shadow traffic against eval suites to detect drift post-release. See the [Continuous Evaluation concept card](../../concepts/cards/continuous-evaluation.md).

**Example:** Nightly job scores 500 sampled prod queries with LLM judge against rubric.

**Evidence of understanding:** Alert when rolling 7-day faithfulness drops below threshold versus launch baseline.

### Canaries

Canaries route small traffic percentage to new versions before full rollout. See the [Canaries concept card](../../concepts/cards/canaries.md).

**Example:** 5% traffic to new embedding index for 24h comparing recall and latency.

**Evidence of understanding:** Auto-rollback canary if error rate or primary metric degrades beyond bound.

### FinOps

FinOps tracks and optimizes AI spend—tokens, GPU hours, API fees—against business value. See the [FinOps concept card](../../concepts/cards/finops.md).

**Example:** Dashboard shows cost per successful ticket deflection by model route.

**Evidence of understanding:** Monthly review: top three cost drivers and optimization actions with owner.

## Worked example

**Situation:** Production traces show occasional wrong answers after retrieval provider blips; finance wants cost attribution per feature.

**Baseline:** Logs only final response text.

**Application:** Instrument full request trace (model version, retrieval latency, validation outcome), inject failure drills for provider/retrieval/validation, canary releases with automatic rollback on eval regression.

**Test cases:** (1) Normal: full trace captured. (2) Boundary: partial trace when tool times out. (3) Adversarial: validation bypass bug ships in canary.

**Measurement:** MTTR on injected failures, trace completeness %, cost per successful request by stage.

**Design question:** Which signal triggers rollback fastest with lowest false positives?

## Worked walkthrough

### Use traces to check that recovery actually happened

The fixture shows a candidate dropping from 0.85 to 0.79. The decline is six percentage points and exceeds the permitted three points. Restore the baseline revision and replay the failed case with a known ordinary case. Verify which revision served them so normal-looking output cannot conceal a stale router configuration.

A trace connects request, retrieval, generation, and validation decisions. Save approved IDs, timing, version and outcome. Record consent and retention rules for any captured content. A short replay can use synthetic fixtures carrying the same failure conditions without collecting raw private inputs.

Cost tracking should include retries, fallbacks, and human review. Compare verified outcomes, cost, and latency on the same workload. A canary is useful only if a designated operator can detect the failed gate and restore a tested combination of versions.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
canary = {"success_rate": 0.79, "baseline": 0.85, "threshold": -0.03}
delta = canary["success_rate"] - canary["baseline"]
action = "rollback" if delta < canary["threshold"] else "promote"
print({"delta": round(delta, 3), "action": action})
```

## Engineering practice

Replay the rollback example at two candidate scores. Record the selected version, the gate result, and the request you would use to verify recovery.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/11-training-serving-and-ai-operations.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 11.6](../../labs/1106-llmops.md) for the local commands and test scaffold.

## Knowledge check

1. Candidate quality falls six points in the example. What action does the fixture take?
2. Which fields help explain the rollback without storing full request content?
3. Which request would you replay after restoring the previous version?

??? question "Answer guidance"
    1. It rolls back.
    2. Use approved identifiers, configuration versions, latency, and failure stages.
    3. Replay the failed case and a routine case to check both recovery and ordinary service.

## Failure clinic

**Diagnosis exercise:** Which fields help explain the rollback without storing full request content?

??? question "Diagnosis guidance"
    Use approved identifiers, configuration versions, latency, and failure stages.

## Evidence and further study

- Hu et al. — LoRA
- Ouyang et al. — InstructGPT
- Official inference-server documentation

## Continue

[← Deployment and Routing](05-deployment-and-routing.md) · [Course outline](index.md#course-outline){ .study-overview } · [Course project →](index.md#course-project)
{: .study-directions .study-directions--footer }
