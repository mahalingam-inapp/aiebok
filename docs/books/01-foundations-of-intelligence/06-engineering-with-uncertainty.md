# 1.6 — Engineering with Uncertainty

<p class="study-position" data-course="01-foundations-of-intelligence" data-lecture="06-engineering-with-uncertainty.md">Learning and decisions · Lecture 6 of 6</p>

[← Learning and Generalization](05-learning-and-generalization.md) · [Course outline](index.md#course-outline){ .study-overview } · [Course project →](index.md#course-project)
{: .study-directions }

??? note "Jump to a lecture"

    **Goals and representations**

    - [What Intelligence Means](01-what-intelligence-means.md)
    - [From Symbols to Statistics](02-from-symbols-to-statistics.md)

    **Search and mathematics**

    - [Search, Planning, and Decisions](03-search-planning-and-decisions.md)
    - [The Mathematics Engineers Need](04-the-mathematics-engineers-need.md)

    **Learning and decisions**

    - [Learning and Generalization](05-learning-and-generalization.md)
    - **Engineering with Uncertainty** (current)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/01-foundations-of-intelligence.ipynb){ download } · Use the exercise under **Lecture 06**.

## Before you begin

- No AI background required
- Comfort reading simple Python
- Basic algebra

## Why this chapter exists

Take the same four report scores and try different dispatch thresholds. Calculate the cost of each policy and see where human review could help.

## When an uncertain alert still needs action

The estimator assigns a 0.4 probability that a lift report is urgent. Manual review costs about two minutes. Leaving a rider stranded much longer would be far more costly than a review.

A probability estimate can inform two policies with different action costs. Route midrange scores to a reviewer and choose the thresholds using measured errors and staffing capacity. Check that 0.4 means something similar across the stations before carrying it into a new policy.

## Learning objectives

- Compute policy cost from false alarms and missed reports.
- Compare thresholds on the same four reports.
- Describe when human review is a feasible fallback.

!!! note "Enduring principle"
    Set the action policy using the consequences of errors and the capacity to review cases.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Estimated risk</li><li>Compare action and error costs</li><li>Act, wait, or request review</li></ol>

## Core concepts

### Calibration

Calibration asks whether groups of predicted probabilities match their observed event frequencies. Roughly 70 of 100 comparable reports scored near 0.7 should prove urgent if the score is calibrated on that population. A score can still rank reports well even if its numeric probabilities are unreliable.

[Review Calibration](../../concepts/cards/calibration.md)

### Decision Thresholds

A threshold couples a score to an action. With a cutoff of 0.50, a score of 0.48 waits and 0.61 goes to dispatch. The scores can stay fixed while an operations team changes the cutoff to reflect staffing or the cost of missing an emergency.

[Review Decision Thresholds](../../concepts/cards/decision-thresholds.md)

### Expected Cost

Start with the cost on labeled examples. Multiply each kind of error by its assigned cost and sum the products. Divide by the sample size for mean cost per report. To estimate future expected cost, use representative reports and revisit costs under the actual dispatch policy.

[Review Expected Cost](../../concepts/cards/expected-cost.md)

### Abstention

Abstention sends a report to another path when the automation cannot make a reliable decision. A band around the cutoff can route cases to review. Test what happens when the review queue is full and decide how long a report may wait.

[Review Abstention](../../concepts/cards/abstention.md)

### Human Review

A reviewer needs the original report, relevant evidence, and authority to override the suggestion. Record the verified outcome and the review delay. This helps determine both whether review caught errors and whether it happened in time.

[Review Human Review](../../concepts/cards/human-review.md)

## Worked example

**Situation:** Four reports have scores. Two later prove urgent.

**Baseline:** Send every report directly for inspection.

**Application:** Compare threshold 0.50, which sends both urgent reports, against 0.70, which misses one in the fixture.

**Test cases:** Thresholds 0.30, 0.50, 0.70, and 0.95 on the same cases.

**Measurement:** Count unnecessary dispatches and missed urgent reports. Apply the agreed costs separately.

**Design question:** If the cost of a missed urgent report changes, what must be recomputed before choosing a policy?

<figure class="lecture-figure" markdown="1">

![On the four labeled reports, a low cutoff wastes dispatches and a high cutoff misses urgent reports. The zero at 0.50 describes this sample.](../../assets/illustrations/foundations-06.png)

<figcaption>On the four labeled reports, a low cutoff wastes dispatches and a high cutoff misses urgent reports. The zero at 0.50 describes this sample.</figcaption>
</figure>

### Price a missed dispatch before choosing a threshold

A model gives four reports scores of 0.92, 0.61, 0.48, and 0.33. The first two prove urgent. The other two are routine. For this experiment an unnecessary dispatch costs 2 units and a missed urgent report costs 20. Those numbers are policy choices.

At a threshold of 0.30 all reports are sent. Two are unnecessary, for a total cost of 4. At 0.50 the first two are sent and the other two wait, for a cost of zero on these cases. At 0.70 only the highest score is sent. One urgent report is missed, so the cost jumps to 20.

Sending fewer reports directly can make sense if a person can examine near-threshold cases promptly. Manual review also has a cost and a capacity limit. Test any chosen threshold on a separate group. Four examples demonstrate how the cost is calculated. They cannot establish a good threshold for a new station.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
reports = [(0.92, True), (0.61, True), (0.48, False), (0.33, False)]

def count_cost(threshold):
    unnecessary = sum(score >= threshold and not urgent for score, urgent in reports)
    missed = sum(score < threshold and urgent for score, urgent in reports)
    return unnecessary, missed, 2 * unnecessary + 20 * missed

for threshold in (0.30, 0.50, 0.70, 0.95):
    print(threshold, count_cost(threshold))
assert count_cost(0.30) == (2, 0, 4)
assert count_cost(0.50) == (0, 0, 0)
assert count_cost(0.70) == (0, 1, 20)
```

**Read the result.** These are observed costs on four labeled examples. An expected cost for a future request would require calibrated outcome probabilities and explicit action costs.

## Engineering practice

Double the cost of a missed urgent report. Recalculate the total cost at each threshold and identify which totals changed.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/01-foundations-of-intelligence.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 1.6](../../labs/0106-engineering-with-uncertainty.md) for the local commands and test scaffold.

## Knowledge check

1. Which labeled examples are missed at threshold 0.70?
2. Why can't the zero cost at 0.50 prove this threshold will work elsewhere?
3. What evidence is needed for a manual-review route?

??? question "Answer guidance"
    1. The urgent report with score 0.61.
    2. The four cases are a small synthetic fixture used for comparison.
    3. Measure reviewer capacity, turnaround, and errors on cases sent to review.

## Failure clinic

**Diagnosis exercise:** Why can't the zero cost at 0.50 prove this threshold will work elsewhere?

??? question "Diagnosis guidance"
    The four cases are a small synthetic fixture used for comparison.

If unnecessary dispatches fall while misses rise, count both kinds of errors at the old and new cutoffs on the same labeled reports. A live comparison also needs to check whether staffing or case mix changed.

## Architecture lens

Keep the threshold as a versioned policy outside the scoring function. Record which version selected an action, its score, and the verified outcome once available. Review changes in queue volume and misses before adopting a new policy.

## Evolution lens

A calibrated model can make it easier to compare policies across thresholds. Evaluate calibration under the new station's conditions and measure delays introduced by the review queue before automating more reports.

## Mastery question

What happens if an unnecessary dispatch costs 25 while a miss still costs 20?

??? tip "Compare your answer"
    On the fixture, the all-dispatch policy costs 50 and the one-dispatch policy costs 20. The 0.50 cutoff still has zero cost on these four cases. Real costs and representative held-out reports determine which policy to try.

## Evidence and further study

- Russell & Norvig — Artificial Intelligence: A Modern Approach
- Sutton & Barto — Reinforcement Learning: An Introduction

## Continue

[← Learning and Generalization](05-learning-and-generalization.md) · [Course outline](index.md#course-outline){ .study-overview } · [Course project →](index.md#course-project)
{: .study-directions .study-directions--footer }
