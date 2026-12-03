# 2.6 — The ML Lifecycle

<p class="study-position" data-course="02-machine-learning-systems" data-lecture="06-the-ml-lifecycle.md">Evidence and lifecycle · Lecture 6 of 6</p>

[← Evaluation and Error Analysis](05-evaluation-and-error-analysis.md) · [Course outline](index.md#course-outline){ .study-overview } · [Course project →](index.md#course-project)
{: .study-directions }

??? note "Jump to a lecture"

    **Problem framing and supervised models**

    - [Problems, Data, and Baselines](01-problems-data-and-baselines.md)
    - [Supervised Learning](02-supervised-learning.md)

    **Representations and neural networks**

    - [Unsupervised and Representation Learning](03-unsupervised-and-representation-learning.md)
    - [Neural Networks](04-neural-networks.md)

    **Evidence and lifecycle**

    - [Evaluation and Error Analysis](05-evaluation-and-error-analysis.md)
    - **The ML Lifecycle** (current)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/02-machine-learning-systems.ipynb){ download } · Use the exercise under **Lecture 06**.

## Before you begin

- Course 01 or equivalent experience
- Basic Python
- Graphs and averages

## Why this chapter exists

Connect data, experiments, models, releases, monitoring, drift, retraining, and retirement into an accountable lifecycle.

## Assign the person who can roll back

A form release changes how the unit number is encoded. The model keeps scoring requests, but the technician tool cannot use half the routes.

Monitor the output contract and the completed handoff, not just model uptime. Tie training data, model, and form versions together. Give a named operator a reversible route to the queue staff already know.

!!! note "Enduring principle"
    A trained model is an artifact; value and risk emerge from its full operating system.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Versioned data and model</li><li>Validate and deploy</li><li>Observe drift</li><li>Roll back or retrain</li></ol>

## Core concepts

### Experiment Tracking

Experiment tracking logs hyperparameters, data versions, metrics, and artifacts for every training run. Without it, teams cannot reproduce or compare results. See the [Experiment Tracking concept card](../../concepts/cards/experiment-tracking.md).

**Example:** Logging learning rate, seed, and dataset hash explains why run 47 beat run 46.

**Evidence of understanding:** Reproduce a logged run from its metadata and verify metric within 1% of the original.

### Model Registry

A model registry stores versioned models with stage labels—staging, production, archived—and metadata for audit. It is the handoff point between ML and serving teams. See the [Model Registry concept card](../../concepts/cards/model-registry.md).

**Example:** Promoting v3.2 to production requires passing eval gates linked in the registry entry.

**Evidence of understanding:** Trace one production prediction back to registry version, training data hash, and eval report.

### Data Validation

Data validation checks schema, ranges, distributions, and freshness of incoming data before training or inference. Silent schema drift breaks pipelines quietly. See the [Data Validation concept card](../../concepts/cards/data-validation.md).

**Example:** A new optional field arriving as null for 40% of rows should block training until investigated.

**Evidence of understanding:** Run validation rules on daily ingest and alert when any column exceeds drift thresholds.

### Drift

Drift is change in input or label distributions over time—covariate, prior, or concept drift. Unmonitored drift erodes model value without code changes. See the [Drift concept card](../../concepts/cards/drift.md).

**Example:** New product vocabulary after a launch shifts ticket text while labels stay stable—covariate drift.

**Evidence of understanding:** Monitor population stability index or embedding centroid shift weekly with alert thresholds.

### Monitoring

Monitoring observes live inputs, outputs, latency, errors, and business metrics continuously. It connects production behavior to retraining and incident response. See the [Monitoring concept card](../../concepts/cards/monitoring.md).

**Example:** A spike in abstention rate may signal upstream data breakage before users complain.

**Evidence of understanding:** Dashboard p95 latency, error rate, and task success with alerts tied to runbooks.

## Worked example

**Situation:** The prediction service moves to production; six months later income verification vendor changes JSON schema silently.

**Baseline:** Deploy model once with no monitoring—silent feature nulling.

**Application:** Define ML lifecycle checklist: data validation on ingest, model registry version, shadow deploy, drift alarms on feature null rate and PSI, documented rollback to prior artifact.

**Test cases:** (1) Normal: weekly retrain with stable schema. (2) Boundary: partial null spike on one feature 2%→40%. (3) Adversarial: schema rename bypassing validation rules.

**Measurement:** Time-to-detect drift, rollback duration, and decision quality before/after rollback.

**Design question:** Which monitor fires first—data validation or outcome-based performance—and why?

## Worked walkthrough

### Localize a release failure before moving the model

One intake record contains income 42,000 and debt 1,200. Another arrives with income missing. The required-field check accepts the first and holds the second. Compare the number of held requests on each version of the ingestion pipeline. If valid records suddenly become incomplete only after a parser rollout, inspect changes to that parser before retraining the model.

Use two clocks. The null-rate metric arrives as soon as the features are processed. The label may arrive days later when the case closes. An early alarm can justify a hold, but evaluating a change in prediction quality needs the delayed labels. Likewise, a shift in which channels customers use is a change in inputs and may occur without a change in the relation between inputs and outcomes.

Record the compatible versions of the parser, feature schema, and model in the release record. If you restore a model that expects an old schema while the new parser stays active, the original defect can remain. Replay a complete request and a missing-field case after restoring the compatible versions.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
required = {"income", "debt"}

def check_required(row):
    return sorted(field for field in required if row.get(field) is None)

records = [
    {"income": 42000, "debt": 1200},
    {"income": None, "debt": 1200},
]
for record in records:
    missing = check_required(record)
    print({"missing": missing, "action": "hold request" if missing else "serve"})
assert check_required(records[0]) == []
assert check_required(records[1]) == ["income"]
```

**Read the result.** The first request passes the required-field check and the second is held. A release rollback needs evidence of a broader regression, such as a rise in invalid features after a rollout.

## Engineering practice

Run the complete and incomplete records. Add a record with debt missing, then check the reported field. Explain why one bad request may call for a hold while a sudden rise in invalid records may justify rollback.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/02-machine-learning-systems.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 2.6](../../labs/0206-the-ml-lifecycle.md) for the local commands and test scaffold.

## Knowledge check

1. The candidate starts returning null income values after a schema change. What signal can you inspect before final labels arrive?
2. The previous model is available but expects the old feature schema. What has to roll back with it?
3. Which evidence would justify trying again?

??? question "Answer guidance"
    1. Compare null rates and schema validation failures with the prior release.
    2. Restore the compatible feature pipeline or deploy a verified adapter along with the model.
    3. Replay representative requests end to end with the compatible versions and confirm the null spike is gone.

## Failure clinic

**Diagnosis exercise:** The previous model is available but expects the old feature schema. What has to roll back with it?

??? question "Diagnosis guidance"
    Restore the compatible feature pipeline or deploy a verified adapter along with the model.

## Evidence and further study

- James et al. — [An Introduction to Statistical Learning](https://www.statlearning.com/)
- Ioffe and Szegedy — [Batch Normalization](https://arxiv.org/abs/1502.03167)
- Mitchell — Machine Learning

## Continue

[← Evaluation and Error Analysis](05-evaluation-and-error-analysis.md) · [Course outline](index.md#course-outline){ .study-overview } · [Course project →](index.md#course-project)
{: .study-directions .study-directions--footer }
