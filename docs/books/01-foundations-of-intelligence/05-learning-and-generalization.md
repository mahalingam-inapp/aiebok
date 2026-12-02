# 1.5 — Learning and Generalization

<p class="study-position" data-course="01-foundations-of-intelligence" data-lecture="05-learning-and-generalization.md">Learning and decisions · Lecture 5 of 6</p>

[← The Mathematics Engineers Need](04-the-mathematics-engineers-need.md) · [Course outline](index.md#course-outline){ .study-overview } · [Engineering with Uncertainty →](06-engineering-with-uncertainty.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Goals and representations**

    - [What Intelligence Means](01-what-intelligence-means.md)
    - [From Symbols to Statistics](02-from-symbols-to-statistics.md)

    **Search and mathematics**

    - [Search, Planning, and Decisions](03-search-planning-and-decisions.md)
    - [The Mathematics Engineers Need](04-the-mathematics-engineers-need.md)

    **Learning and decisions**

    - **Learning and Generalization** (current)
    - [Engineering with Uncertainty](06-engineering-with-uncertainty.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/01-foundations-of-intelligence.ipynb){ download } · Use the exercise under **Lecture 05**.

## Before you begin

- No AI background required
- Comfort reading simple Python
- Basic algebra

## Why this chapter exists

Fit two predictors to three queue sizes, then compare their forecasts for larger queues. See how a change in staffing can disrupt a good fit.

## A new station breaks the naming shortcut

The training set calls every lift near the old North Gate ‘NG’. A new station uses the same abbreviation for a bus stand. Early pilot accuracy looked excellent on a random sample of old tickets.

Hold out whole stations or newer periods. A random split can put near-duplicate messages in training and evaluation. Comparing results on an unseen station tests whether the routing behavior depends on a general signal or on a remembered abbreviation.

## Learning objectives

- Separate fitting from prediction.
- Compare models on examples they have yet to see.
- Explain how a staffing change could affect errors.

!!! note "Enduring principle"
    Test predictions on cases that represent future conditions.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Labeled examples</li><li>Fit on training rows</li><li>Freeze the model</li><li>Score a held-out group</li></ol>

## Core concepts

### Training

Training uses examples to set parameters or store records. The lookup saves each observed queue length and duration. The line uses all three pairs to estimate one slope. They use the same examples and retain different kinds of information.

[Review Training](../../concepts/cards/training.md)

### Inference

Inference uses what was learned to answer a new input. A queue of size four goes through both trained models without becoming training data. Keep predictions separate from outcomes until the wait time is measured.

[Review Inference](../../concepts/cards/inference.md)

### Generalization

Generalization means producing useful answers for examples the model did not see during training. Reserve whole shifts or stations if those are the conditions you plan to serve. Nearby reports from the same shift could otherwise appear on both sides of a split.

[Review Generalization](../../concepts/cards/generalization.md)

### Bias And Variance

A simple line can miss a genuine bend in the data, a form of bias. A flexible model can swing noticeably when one measurement changes, a form of variance. Try replacing the six-minute training observation with seven and compare how the fitted line and a lookup react at an unseen queue size.

[Review Bias And Variance](../../concepts/cards/bias-and-variance.md)

### Distribution Shift

Distribution shift occurs when deployment changes the kinds of observations or the relationship you learned. If overnight staffing is lower, four queued cases could take 16 minutes instead of eight. Add labeled overnight cases to evaluation and check errors separately.

[Review Distribution Shift](../../concepts/cards/distribution-shift.md)

## Worked example

**Situation:** Priya estimates review time from the number of cases waiting.

**Baseline:** Memorize the training pairs and default to zero for an unseen queue size.

**Application:** Fit a line through zero on three queue sizes. Compare both candidates on separate queue sizes four and five.

**Test cases:** Known queue size, new queue size, and a holdout with a staffing change.

**Measurement:** Compare training and held-out mean squared error.

**Design question:** What does a clean synthetic holdout tell you, and which change would still need testing?

<figure class="lecture-figure" markdown="1">

![Both models fit the three training points. At new queue sizes, the lookup returns zero and the fitted line continues to predict.](../../assets/illustrations/foundations-05.png)

<figcaption>Both models fit the three training points. At new queue sizes, the lookup returns zero and the fitted line continues to predict.</figcaption>
</figure>

### Hold back the cases that matter

Suppose a help desk sees one, two, and three cases in successive sample periods. The corresponding workload is two, four, and six minutes. A lookup table reproduces those answers exactly. A line of the form “minutes = slope × cases” also fits those three examples with slope 2.

Give both models periods with four and five cases, withholding those periods during fitting. The lookup defaults to zero for an unseen key. The line returns eight and ten. On these synthetic points the line matches both outcomes. The lookup misses by eight and ten. Squaring those errors and averaging gives (64 + 100) ÷ 2 = 82 minutes squared.

The fixture was built around a straight line and favors the linear model. A real service may slow down as the queue grows. Add a period with a different staffing level and examine the errors. Keep entire periods or stations separate when close variants would otherwise appear in both training and evaluation.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
train = [(1, 2), (2, 4), (3, 6)]
held_out = [(4, 8), (5, 10)]

known = dict(train)
slope = sum(x * y for x, y in train) / sum(x * x for x, _ in train)

def mse(predict, rows):
    return sum((predict(x) - y) ** 2 for x, y in rows) / len(rows)

lookup = lambda x: known.get(x, 0)
line = lambda x: slope * x
for name, model in [("lookup", lookup), ("line", line)]:
    print(name, "train:", mse(model, train), "held out:", mse(model, held_out))
assert mse(lookup, held_out) == 82
assert mse(line, held_out) == 0
```

## Engineering practice

Change the observed time at holdout queue size five from 10 to 15 minutes. Recompute the fitted line's holdout error.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/01-foundations-of-intelligence.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 1.5](../../labs/0105-learning-and-generalization.md) for the local commands and test scaffold.

## Knowledge check

1. Which inputs were held out?
2. Why did the lookup fail on them?
3. What harder split would you try with real data?

??? question "Answer guidance"
    1. Queue sizes four and five.
    2. They were never keys in the lookup.
    3. Hold out a later period or an unseen station.

## Failure clinic

**Diagnosis exercise:** Why did the lookup fail on them?

??? question "Diagnosis guidance"
    They were never keys in the lookup.

If training and holdout errors both look unusually low, check for repeated shifts in the two sets or features measured after review. If errors rise only overnight, compare staffing and queue sizes with those in the training set.

## Architecture lens

Record the time range, stations, and staffing used to fit the model. Keep an evaluation period outside that range, and record each prediction before its true review time becomes available.

## Evolution lens

A more flexible model can capture saturation when staff hit capacity. Fit it only after adding examples from busy shifts, and compare it with the line on a later shift. The holdout decides whether the added flexibility helped.

## Mastery question

Would a test restricted to queue sizes one through three tell you whether either model handles five?

??? tip "Compare your answer"
    It measures performance on familiar sizes. Add held-out periods spanning the larger queue sizes expected in service, then report errors separately for the busiest periods.

## Evidence and further study

- Russell & Norvig — Artificial Intelligence: A Modern Approach
- Sutton & Barto — Reinforcement Learning: An Introduction

## Continue

[← The Mathematics Engineers Need](04-the-mathematics-engineers-need.md) · [Course outline](index.md#course-outline){ .study-overview } · [Engineering with Uncertainty →](06-engineering-with-uncertainty.md)
{: .study-directions .study-directions--footer }
