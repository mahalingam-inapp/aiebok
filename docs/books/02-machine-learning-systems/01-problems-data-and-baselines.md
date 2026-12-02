# 2.1 — Problems, Data, and Baselines

<p class="study-position" data-course="02-machine-learning-systems" data-lecture="01-problems-data-and-baselines.md">Problem framing and supervised models · Lecture 1 of 6</p>

[Course outline](index.md#course-outline){ .study-overview } · [Supervised Learning →](02-supervised-learning.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Problem framing and supervised models**

    - **Problems, Data, and Baselines** (current)
    - [Supervised Learning](02-supervised-learning.md)

    **Representations and neural networks**

    - [Unsupervised and Representation Learning](03-unsupervised-and-representation-learning.md)
    - [Neural Networks](04-neural-networks.md)

    **Evidence and lifecycle**

    - [Evaluation and Error Analysis](05-evaluation-and-error-analysis.md)
    - [The ML Lifecycle](06-the-ml-lifecycle.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/02-machine-learning-systems.ipynb){ download } · Use the exercise under **Lecture 01**.

## Before you begin

- Course 01 or equivalent experience
- Basic Python
- Graphs and averages

## Why this chapter exists

Frame an ML task before choosing an algorithm. Define the unit of prediction, target, decision, population, time boundary, data availability, and a simple baseline.

## Define urgency before opening a notebook

The historical priority field reflects which jobs a supervisor eventually expedited. It also reflects who called repeatedly. Training directly on that field could teach the system to give quieter residents slower service.

Choose an operational label such as whether verified conditions demand a same-day visit. Establish a rules baseline using information available at intake. Inspect a small sample with the maintenance team before deciding whether older labels can be reused.

!!! note "Enduring principle"
    Most model failures begin as problem or data-definition failures.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Workflow outcome</li><li>Define the target and split</li><li>Score a simple baseline</li></ol>

## Core concepts

### Problem Framing

Problem framing defines the unit of prediction, target label, decision, population, and time boundary before choosing algorithms. A poorly specified target can make an otherwise accurate model useless for the intended decision. See the [Problem Framing concept card](../../concepts/cards/problem-framing.md).

**Example:** Predicting whether a ticket reopens within seven days uses a later yes-or-no label. Summarizing the ticket needs criteria such as whether it preserves the resolution and omits unsupported claims. Both can be evaluated once the outputs and criteria are defined.

**Evidence of understanding:** Write the prediction unit, label definition, and decision rule; verify each is observable in production logs.

### Features And Labels

Features are inputs available when a prediction is made. Labels are outcomes used for training and evaluation and can arrive later. A feature computed using a later outcome can make offline scores look better than real predictions. See the [Features And Labels concept card](../../concepts/cards/features-and-labels.md).

**Example:** Using 'time to resolution' as a feature to predict escalation leaks the outcome into the input.

**Evidence of understanding:** For each feature, document availability timestamp relative to prediction time and reject any post-outcome fields.

### Sampling

Sampling draws next tokens from the predicted distribution rather than always taking the argmax. It enables diverse outputs but introduces nondeterminism unless seeded. See the [Sampling concept card](../../concepts/cards/sampling.md).

**Example:** Creative writing uses sampling; factual extraction often uses greedy or low-temperature decoding.

**Evidence of understanding:** Generate 20 completions at temperature 0 versus 1 and measure factual consistency.

### Data Leakage

Data leakage lets information from the target or future timesteps into features or labels during training. It inflates offline metrics while production performance collapses. See the [Data Leakage concept card](../../concepts/cards/data-leakage.md).

**Example:** Including the support agent's resolution note written after closure as a feature perfectly predicts reopen—uselessly.

**Evidence of understanding:** Run a feature audit: remove each suspicious column and watch for unrealistic AUC drops that signal leakage.

### Baselines

Baselines are simple reference methods—majority class, linear model, keyword rules—that quantify what complexity must beat. Without them, teams cannot justify neural networks or LLMs. See the [Baselines concept card](../../concepts/cards/baselines.md).

**Example:** A TF–IDF logistic regression baseline on ticket routing sets the bar before trying embeddings.

**Evidence of understanding:** Report baseline and candidate metrics on identical splits; require statistically meaningful uplift for release.

## Worked example

**Situation:** A lender needs a prediction service whose errors can be explained across customer groups. Product asks for "approve/deny" but data only has past committee decisions.

**Baseline:** Predict majority class (approve) for every application—high accuracy, useless for risk.

**Application:** Frame unit of prediction (application at submission time), label (committee decision within 30 days), forbid future payment behavior as features, split by application date and customer entity, and ship a frequency baseline before any complex model.

**Test cases:** (1) Normal: complete application with stable income fields. (2) Boundary: application submitted at midnight UTC boundary. (3) Adversarial: duplicate applications with synchronized IDs leaking target via entity overlap in train and test.

**Measurement:** AUC vs baseline, slice metrics by region, and leakage audit checklist pass/fail.

**Design question:** Which feature would you ban first after a leakage review, and how would slice metrics expose it?

## Follow the code

Run the Python example and compare its output with your prediction.

```python
apps = [
    {"id": 1, "income": 80000, "decision": 1},
    {"id": 2, "income": 40000, "decision": 0},
    {"id": 3, "income": 120000, "decision": 1},
]
baseline_rate = sum(a["decision"] for a in apps) / len(apps)
pred = 1 if baseline_rate >= 0.5 else 0
acc = sum(pred == a["decision"] for a in apps) / len(apps)
print({"majority_pred": pred, "accuracy": round(acc, 3)})
```

## Engineering practice

Draw a split for six synthetic tickets, two of which share an incident ID. Reserve the newest incident and show which features exist before a new ticket is routed.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/02-machine-learning-systems.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 2.1](../../labs/0201-problems-data-and-baselines.md) for the local commands and test scaffold.

## Knowledge check

1. Four of six tickets are routine. What accuracy does always predicting routine achieve?
2. A feature records which team closed the ticket. Can you use it to predict the queue at intake?
3. How should you split data if copies of a ticket share one incident ID?

??? question "Answer guidance"
    1. Four out of six, or about 67%.
    2. No. The closing team is recorded after the prediction.
    3. Keep all copies of an incident together. Use later incidents to test performance on future traffic.

## Failure clinic

**Diagnosis exercise:** A feature records which team closed the ticket. Can you use it to predict the queue at intake?

??? question "Diagnosis guidance"
    No. The closing team is recorded after the prediction.

## Evidence and further study

- Hastie, Tibshirani & Friedman — The Elements of Statistical Learning
- Mitchell — Machine Learning

## Continue

[Course outline](index.md#course-outline){ .study-overview } · [Supervised Learning →](02-supervised-learning.md)
{: .study-directions .study-directions--footer }
