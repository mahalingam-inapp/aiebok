# 11.5 — Deployment and Routing

<p class="study-position" data-course="11-training-serving-and-ai-operations" data-lecture="05-deployment-and-routing.md">Deployment and operations · Lecture 5 of 6</p>

[← Inference Infrastructure](04-inference-infrastructure.md) · [Course outline](index.md#course-outline){ .study-overview } · [LLMOps →](06-llmops.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Model adaptation and post-training**

    - [Choosing Adaptation](01-choosing-adaptation.md)
    - [Post-Training Methods](02-post-training-methods.md)

    **Datasets and inference infrastructure**

    - [Dataset Engineering](03-dataset-engineering.md)
    - [Inference Infrastructure](04-inference-infrastructure.md)

    **Deployment and operations**

    - **Deployment and Routing** (current)
    - [LLMOps](06-llmops.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/11-training-serving-and-ai-operations.ipynb){ download } · Use the exercise under **Lecture 05**.

## Before you begin

- Courses 02, 04, and 10 or equivalent experience
- Containers and APIs
- Performance measurement

## Why this chapter exists

Design containers, serverless endpoints, Kubernetes, autoscaling, routing, fallbacks, regional placement, and disaster recovery.

## Make fallback independent enough to help

The primary candidate times out during payroll. Its fallback uses the same overloaded service and fails during the same window.

Test a degraded mode that can run under different constraints, even if it only creates a review task. Verify that the user sees the status and knows who owns the next action.

!!! note "Enduring principle"
    Deployment choices allocate control, cost, latency, and operational burden.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Request and service limits</li><li>Route to an eligible backend</li><li>Validate response or fall back</li></ol>

## Core concepts

### Containers

Containers package model servers with dependencies for reproducible deployment across environments. See the [Containers concept card](../../concepts/cards/containers.md).

**Example:** Docker image pins CUDA, Python, and model weights hash for prod inference.

**Evidence of understanding:** Scan container image for CVEs; block deploy on critical unfixed vulnerabilities.

### Autoscaling

Autoscaling adjusts inference replica count based on CPU, GPU utilization, or queue depth. See the [Autoscaling concept card](../../concepts/cards/autoscaling.md).

**Example:** Scale GPU pods from 2 to 10 when p95 queue wait exceeds 500ms.

**Evidence of understanding:** Load spike test verifies scale-up within target minutes without error burst.

### Model Routing

Model routing directs requests to appropriate models by task, risk, cost, or latency policy. See the [Model Routing concept card](../../concepts/cards/model-routing.md).

**Example:** Regex on ticket category routes billing to fine-tuned small model, general to large.

**Evidence of understanding:** Log route decisions; compare blended cost and quality versus single-model baseline.

### Fallbacks

Fallbacks switch to alternate models, cached answers, or human handoff when primary path fails. See the [Fallbacks concept card](../../concepts/cards/fallbacks.md).

**Example:** If primary API 503, serve smaller local model with degraded-quality banner.

**Evidence of understanding:** Chaos-test primary failure; verify fallback activates within SLA with metric logged.

### Resilience

Resilience designs for partial failure—retries, circuit breakers, multi-region—without total service loss. See the [Resilience concept card](../../concepts/cards/resilience.md).

**Example:** Circuit breaker stops calling failing embedding API after 50% errors, uses lexical only.

**Evidence of understanding:** Fault injection test: verify graceful degradation and recovery per runbook.

## Worked example

**Situation:** Team chooses between hosted API and self-hosted Kubernetes for inference with rollback requirements.

**Baseline:** Direct latest-model endpoint in production code.

**Application:** Write ADR comparing containers vs serverless vs hosted: control, cost at forecast load, latency, failover, regional placement, disaster recovery, model routing and fallbacks.

**Test cases:** (1) Normal: primary model available. (2) Boundary: provider outage triggers fallback. (3) Adversarial: silent provider behavior change without version pin.

**Measurement:** Failover time, cost at 1M req/mo, ops burden score (1–5).

**Design question:** What requirement forces self-host despite higher ops burden?

## Worked walkthrough

### Decide which deployment routes are eligible

A hosted model meets the normal workload, but a restricted request cannot use its approved region. Filter routes for data and authorization requirements before price or speed. A cheap fallback in a different region remains ineligible. If no approved route is available, offer a manual path or controlled failure.

A container lets a team control code and dependencies. Autoscaling also needs useful load and readiness signals. Compare a steady workload and a burst, then record the effect of cold starts and unavailable replicas. Keep a stable error result so clients can distinguish a temporary wait from a policy restriction.

Version the route table and the model configuration together. Simulate a primary outage and verify that the fallback meets the minimum contract. Restore the former revision and replay a known request through the deployed entry point, rather than testing an internal function alone.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
options = {"hosted": {"control": 2, "cost": 3}, "self": {"control": 5, "cost": 4}}
need = "data residency strict"
choice = "self" if "residency" in need else "hosted"
print({"choice": choice, **options[choice]})
```

## Engineering practice

Write two routes for a synthetic request. Mark the hosted route prohibited for one data class and test that it cannot be selected even when it is cheaper.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/11-training-serving-and-ai-operations.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 11.5](../../labs/1105-deployment-and-routing.md) for the local commands and test scaffold.

## Knowledge check

1. The hosted route is unavailable. What must be true before sending the same request to a fallback?
2. When would a manual route be acceptable?
3. How would you verify a rollback?

??? question "Answer guidance"
    1. The fallback must satisfy the request's data, authorization, and minimum quality rules.
    2. When the workflow can wait and an accountable reviewer can provide service within the allowed time.
    3. Pin the earlier revision and replay a known request through the actual release path.

## Failure clinic

**Diagnosis exercise:** When would a manual route be acceptable?

??? question "Diagnosis guidance"
    When the workflow can wait and an accountable reviewer can provide service within the allowed time.

## Evidence and further study

- Hu et al. — LoRA
- Ouyang et al. — InstructGPT
- Official inference-server documentation

## Continue

[← Inference Infrastructure](04-inference-infrastructure.md) · [Course outline](index.md#course-outline){ .study-overview } · [LLMOps →](06-llmops.md)
{: .study-directions .study-directions--footer }
