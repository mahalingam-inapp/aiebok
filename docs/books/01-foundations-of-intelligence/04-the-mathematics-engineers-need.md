# 1.4 — The Mathematics Engineers Need

<p class="study-position" data-course="01-foundations-of-intelligence" data-lecture="04-the-mathematics-engineers-need.md">Search and mathematics · Lecture 4 of 6</p>

[← Search, Planning, and Decisions](03-search-planning-and-decisions.md) · [Course outline](index.md#course-outline){ .study-overview } · [Learning and Generalization →](05-learning-and-generalization.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Goals and representations**

    - [What Intelligence Means](01-what-intelligence-means.md)
    - [From Symbols to Statistics](02-from-symbols-to-statistics.md)

    **Search and mathematics**

    - [Search, Planning, and Decisions](03-search-planning-and-decisions.md)
    - **The Mathematics Engineers Need** (current)

    **Learning and decisions**

    - [Learning and Generalization](05-learning-and-generalization.md)
    - [Engineering with Uncertainty](06-engineering-with-uncertainty.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/01-foundations-of-intelligence.ipynb){ download } · Use the exercise under **Lecture 04**.

## Before you begin

- No AI background required
- Comfort reading simple Python
- Basic algebra

## Why this chapter exists

Compare three document vectors to the same query. Calculate which scores depend on a vector's length, then use small examples to connect the math to engineering decisions.

## An average that hides thirty minutes

Five dispatches take 3, 4, 4, 5, and 30 minutes. The manager asks whether the new routing rule is faster. Priya remembers the passenger attached to the last number.

The median is 4 minutes and the mean is 9.2. They answer different questions. Compare typical speed with the fraction over a service deadline so a system can improve its average while still exposing an unacceptable tail.

### Turn the numbers into a decision

| Routing plan | Observed minutes | Median | Cases taking over 10 minutes |
|---|---|---:|---:|
| Current | 3, 4, 4, 5, 30 | 4 | 1 of 5 |
| Review-first trial | 4, 5, 5, 6, 8 | 5 | 0 of 5 |

The current plan serves a typical case a minute faster. The review-first trial avoids the observed 30-minute wait and has a lower mean, 5.6 minutes versus 9.2. Which matters more depends on the dispatch policy. If a rider must be contacted within 10 minutes, the deadline is directly relevant. If there is only one dispatcher, the extra minute on everyday work can still matter.

Five cases are enough to see the trade-off, and far too few to estimate the worst week. Priya would want to record more overnight cases and compare repeat incidents at the same station before endorsing a threshold. The numbers should make her decision more accountable rather than replacing her judgment.

## Learning objectives

- Compute dot product and cosine by hand.
- Explain what changes when a vector is scaled.
- Choose how to handle a vector with no direction.

!!! note "Enduring principle"
    Choose a similarity measure that responds to the properties your task cares about.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Two vectors</li><li>Normalize dot product</li><li>Compare similarity</li><li>Convert scores to weights</li></ol>

## Core concepts

### Vectors

A vector is an ordered list of numbers. In the example, (2, 1) records two units of lift-related evidence and one of station-related evidence. Coordinates have to use the same order across the query and candidates for their comparisons to make sense.

[Review Vectors](../../concepts/cards/vectors.md)

### Matrix Transformations

A matrix applies a linear transformation to a vector. The diagonal matrix with entries 2 and 1 doubles the first coordinate and leaves the second alone, taking (2, 1) to (4, 1). That is one way to give lift terms greater influence before comparing records.

[Review Matrix Transformations](../../concepts/cards/matrix-transformations.md)

### Probability

A probability measures uncertainty on a scale from zero to one. If a well-tested predictor assigns about 0.8 to a group of similar reports, roughly eight out of ten should prove positive. Check that claim on a new group before treating the score as a probability.

[Review Probability](../../concepts/cards/probability.md)

### Entropy

Entropy measures how spread out a probability distribution is. In bits, a 50–50 split between two queues has entropy 1. A 100–0 split has entropy 0. This measures the spread in the assigned probabilities and leaves the question of whether they are accurate to evaluation.

[Review Entropy](../../concepts/cards/entropy.md)

### Gradient Descent

A gradient gives the local direction of steepest increase in a differentiable loss. For loss (w − 2)² and w = 4, the derivative is 4. Subtract a quarter of that derivative to get w = 3. The loss falls from 4 to 1. The step size determines how far the update moves.

[Review Gradient Descent](../../concepts/cards/gradient-descent.md)

## Worked example

**Situation:** A query and three candidate documents are represented by two-dimensional vectors.

**Baseline:** Rank by dot product, which reflects direction and scale.

**Application:** Compute cosine by dividing by both lengths. Then double the first candidate and compare both scores before and after scaling.

**Test cases:** Aligned, orthogonal, zero, and differently scaled vectors.

**Measurement:** Check hand calculations and handle a missing direction explicitly.

**Design question:** When might a larger dot product be caused by length rather than alignment?

<figure class="lecture-figure" markdown="1">

![Follow each arrow from the origin. C is twice Q and has cosine 1. A is closer in direction to Q than B.](../../assets/illustrations/foundations-04.png)

<figcaption>Follow each arrow from the origin. C is twice Q and has cosine 1. A is closer in direction to Q than B.</figcaption>
</figure>

### Do the multiplication before using a library

Represent a query as Q = (2, 1). Compare it with A = (2, 0) and B = (0, 2). The first coordinate can stand for lift-related terms and the second for station-related terms in this toy representation.

To compute the **dot product**, multiply corresponding coordinates and add. Q with A gives 2 × 2 + 1 × 0 = 4. Q with B gives 2 × 0 + 1 × 2 = 2. Now compare Q with C = (4, 2). The dot product is 10. C has a larger magnitude, so the score also reflects its scale.

For **cosine similarity**, divide the dot product by the two vector lengths. A scores about 0.894 and B about 0.447. C points in exactly the same direction as Q, so its cosine is 1. Multiplying C by two doubles the dot product and leaves the cosine at 1. A zero vector has no direction, so the code returns an explicit missing result.

Similarity suggests where to look next. The correctness and permitted use of a retrieved source still have to be checked independently.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
from math import hypot

def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))

def cosine(a, b):
    numerator = dot(a, b)
    lengths = hypot(*a) * hypot(*b)
    return numerator / lengths if lengths else None

query = (2, 1)
for name, v in {"A": (2, 0), "B": (0, 2), "C": (4, 2)}.items():
    print(name, "dot:", dot(query, v), "cosine:", round(cosine(query, v), 3))
assert cosine(query, (0, 0)) is None
assert abs(cosine(query, (4, 2)) - 1) < 1e-12
```

**Read the result.** The printed cosines for A, B, and C are approximately 0.894, 0.447, and 1. The zero vector returns no similarity.

## Engineering practice

Double vector A while holding Q fixed. Calculate dot product and cosine, then confirm both in Python.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/01-foundations-of-intelligence.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 1.4](../../labs/0104-the-mathematics-engineers-need.md) for the local commands and test scaffold.

## Knowledge check

1. Calculate the dot product of Q = (2, 1) and A = (2, 0).
2. What happens to cosine when A is doubled?
3. What happens for a zero vector?

??? question "Answer guidance"
    1. 4.
    2. The direction stays the same, so the cosine is unchanged.
    3. There is no direction, so return a missing similarity.

## Failure clinic

**Diagnosis exercise:** What happens to cosine when A is doubled?

??? question "Diagnosis guidance"
    The direction stays the same, so the cosine is unchanged.

Create a pair whose directions match and whose lengths differ. If cosine changes after scaling, check whether both lengths were included in the denominator. If the query has no terms in the feature set, handle the missing direction before sorting.

## Architecture lens

Version the feature order and scoring method together. If one component emits lift counts first and another reads station counts first, the arithmetic still works and produces a misleading ranking.

## Evolution lens

A learned embedding can replace the toy coordinates with a vector discovered from data. The same scoring question remains. Compare candidate rankings on actual queries before changing the scoring method or representation.

## Mastery question

When could you prefer dot product to cosine?

??? tip "Compare your answer"
    Use dot product if vector magnitude conveys a signal that should influence ranking. Compare a short, highly focused document with a longer, well-supported one and check which score favors the result your reviewers want.

## Evidence and further study

- Russell & Norvig — Artificial Intelligence: A Modern Approach
- Sutton & Barto — Reinforcement Learning: An Introduction

## Continue

[← Search, Planning, and Decisions](03-search-planning-and-decisions.md) · [Course outline](index.md#course-outline){ .study-overview } · [Learning and Generalization →](05-learning-and-generalization.md)
{: .study-directions .study-directions--footer }
