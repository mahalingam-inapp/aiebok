# 2.5 — Evaluation and Error Analysis

<p class="study-position" data-course="02-machine-learning-systems" data-lecture="05-evaluation-and-error-analysis.md">Evidence and lifecycle · Lecture 5 of 6</p>

[← Neural Networks](04-neural-networks.md) · [Course outline](index.md#course-outline){ .study-overview } · [The ML Lifecycle →](06-the-ml-lifecycle.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Problem framing and supervised models**

    - [Problems, Data, and Baselines](01-problems-data-and-baselines.md)
    - [Supervised Learning](02-supervised-learning.md)

    **Representations and neural networks**

    - [Unsupervised and Representation Learning](03-unsupervised-and-representation-learning.md)
    - [Neural Networks](04-neural-networks.md)

    **Evidence and lifecycle**

    - **Evaluation and Error Analysis** (current)
    - [The ML Lifecycle](06-the-ml-lifecycle.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/02-machine-learning-systems.ipynb){ download } · Use the exercise under **Lecture 05**.

## Before you begin

- Course 01 or equivalent experience
- Basic Python
- Graphs and averages

## Why this chapter exists

Choose metrics from the decision context, estimate uncertainty, inspect slices, and turn mistakes into the next experiment.

## Ninety per cent overall is a poor handoff

The pilot routes 90 of 100 tickets correctly. The mobile slice contributes 8 of the 10 failures even though it contributes only 20 tickets. Daniel cannot tell whether the issue is short text or an old adapter.

Report per-slice denominators and inspect the serialized request reaching the model. Fix a contract if the text was lost. If it arrived intact, compare error types and availability of supporting fields before adding model complexity.

!!! note "Enduring principle"
    An aggregate metric can hide the exact population where a system is unsafe or useless.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Predictions and labels</li><li>Count errors by slice</li><li>Inspect examples</li><li>Choose a fix</li></ol>

## Core concepts

### Confusion Matrix

A confusion matrix counts predicted versus actual classes, exposing which errors dominate. It is essential when classes are imbalanced or costs asymmetric. See the [Confusion Matrix concept card](../../concepts/cards/confusion-matrix.md).

**Example:** A router may confuse 'billing' with 'refund' while rarely missing 'outage'—the matrix shows where to invest labeling.

**Evidence of understanding:** Compute per-class precision and recall from the matrix on a stratified test set.

### Precision And Recall

Precision is correctness among positive predictions; recall is coverage of actual positives. Trading them off reflects whether false positives or false negatives hurt more. See the [Precision And Recall concept card](../../concepts/cards/precision-and-recall.md).

**Example:** High recall in safety alerts catches more incidents; high precision in auto-replies avoids annoying customers.

**Evidence of understanding:** Plot precision-recall curve and mark the operating point that meets your cost constraint.

### Calibration

Calibration means predicted probabilities align with observed frequencies—70% confidence should be right about 70% of the time. Uncalibrated scores mislead threshold and cost decisions. See the [Calibration concept card](../../concepts/cards/calibration.md).

**Example:** A medical triage model with miscalibrated probabilities causes undertriage when 0.9 confidence actually means 0.6 accuracy.

**Evidence of understanding:** Plot a reliability diagram and report expected calibration error before setting production thresholds.

### Cross-Validation

Cross-validation rotates train and validation folds to estimate performance variance with limited data. It reduces luck from a single split but must respect temporal or group structure when required. See the [Cross-Validation concept card](../../concepts/cards/cross-validation.md).

**Example:** K-fold on i.i.d. tabular data estimates variance; time-series tasks need forward-chaining instead.

**Evidence of understanding:** Report mean and standard deviation of the metric across folds, not just the best fold.

### Slice Analysis

Slice analysis evaluates metrics on subpopulations—language, product, tenant—to catch aggregate illusions. A model can pass overall while failing high-value segments. See the [Slice Analysis concept card](../../concepts/cards/slice-analysis.md).

**Example:** 95% accuracy overall can hide 60% on enterprise accounts or non-English queries.

**Evidence of understanding:** Define three production-representative slices and require each meets its release threshold.

## Worked example

**Situation:** A review team wants to know how often the model is correct when it flags a positive case.

**Baseline:** Report only overall precision and recall across 200 labeled records.

**Application:** Of 55 positive predictions across all records, 40 are correct. In group B, only 5 of 17 are correct. Precision falls from about 73% to 29%.

**Test cases:** Overall there are 48 actual positives, of which 40 are found. Group B contains 11 actual positives, of which 5 are found.

**Measurement:** Group B recall is about 45% while overall recall is about 83%. Both rates depend on the denominators.

**Design question:** If the group has few labeled examples, how would you decide what evidence to collect before changing the threshold?

<figure class="lecture-figure" markdown="1">

![Overall precision and recall are 73% and 83%. In group B they fall to 29% and 45%. In group B, only 5 of 17 positive predictions are correct.](../../assets/illustrations/ml-05.png)

<figcaption>Overall precision and recall are 73% and 83%. In group B they fall to 29% and 45%. In group B, only 5 of 17 positive predictions are correct.</figcaption>
</figure>

## Worked walkthrough

### Derive both denominators from the confusion matrix

Group B has 5 true positives, 12 false positives, 6 false negatives, and 20 true negatives. If you staff review based on positive predictions, 17 cases arrive and 5 are correct. Precision is 5/17, about 29%. If you ask how many truly urgent cases were found, there were 11 and 5 were found. Recall is 5/11, about 45%. The denominators answer different operational questions.

In the practice variant, two missed cases are recovered and three routine cases are newly flagged. Group B becomes 7 true positives, 15 false positives, 4 false negatives, and 17 true negatives. Its recall rises to 7/11 and its precision to 7/22 on this particular example. The positive queue grows from 17 to 22. Updating the overall counts as well gives recall 42/48 and precision 42/60.

A real threshold experiment needs the original scores. This arithmetic only shows how moving counts changes workload and error rates. Keep the threshold-selection set separate from the final test, report group sizes, and communicate uncertainty when a handful of cases can move a percentage by many points.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
confusion = {"TP": 40, "FP": 15, "FN": 8, "TN": 137}
def metrics(c):
    predicted_positive = c["TP"] + c["FP"]
    actual_positive = c["TP"] + c["FN"]
    precision = c["TP"] / predicted_positive if predicted_positive else None
    recall = c["TP"] / actual_positive if actual_positive else None
    return precision, recall
slice_b = {"TP": 5, "FP": 12, "FN": 6, "TN": 20}
other = {outcome: confusion[outcome] - slice_b[outcome] for outcome in confusion}
assert all(count >= 0 for count in other.values())
for name, counts in (("Overall", confusion), ("Group B", slice_b)):
    precision, recall = metrics(counts)
    print(f"{name}: precision {precision:.1%}, recall {recall:.1%}")
```

**Read the result.** Precision divides correct positives by predicted positives. Recall divides the same correct positives by actual positives. Group B is included in the overall totals.

## Engineering practice

Use the demonstration's overall and group B counts. Model a lower cutoff by moving two group B false negatives to true positives and three true negatives to false positives. Update both group B and overall counts, then recompute precision and recall.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/02-machine-learning-systems.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 2.5](../../labs/0205-evaluation-and-error-analysis.md) for the local commands and test scaffold.

## Knowledge check

1. In a group of 20 urgent reports, a classifier finds 15. What is recall for that group?
2. If reports scored near 0.8 turn out urgent only half the time, what problem does that show?
3. What would lowering the threshold generally do to misses and false alarms on the same cases?

??? question "Answer guidance"
    1. 15 divided by 20, or 75%.
    2. The scores overestimate the observed event rate in that group.
    3. It can recover missed urgent reports and can raise false alarms. Recount both at the new threshold.

## Failure clinic

**Diagnosis exercise:** If reports scored near 0.8 turn out urgent only half the time, what problem does that show?

??? question "Diagnosis guidance"
    The scores overestimate the observed event rate in that group.

## Evidence and further study

- James et al. — [An Introduction to Statistical Learning](https://www.statlearning.com/)
- Ioffe and Szegedy — [Batch Normalization](https://arxiv.org/abs/1502.03167)
- Mitchell — Machine Learning

## Continue

[← Neural Networks](04-neural-networks.md) · [Course outline](index.md#course-outline){ .study-overview } · [The ML Lifecycle →](06-the-ml-lifecycle.md)
{: .study-directions .study-directions--footer }
