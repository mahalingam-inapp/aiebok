# 1.1 — What Intelligence Means

<p class="study-position" data-course="01-foundations-of-intelligence" data-lecture="01-what-intelligence-means.md">Goals and representations · Lecture 1 of 6</p>

[Course outline](index.md#course-outline){ .study-overview } · [From Symbols to Statistics →](02-from-symbols-to-statistics.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Goals and representations**

    - **What Intelligence Means** (current)
    - [From Symbols to Statistics](02-from-symbols-to-statistics.md)

    **Search and mathematics**

    - [Search, Planning, and Decisions](03-search-planning-and-decisions.md)
    - [The Mathematics Engineers Need](04-the-mathematics-engineers-need.md)

    **Learning and decisions**

    - [Learning and Generalization](05-learning-and-generalization.md)
    - [Engineering with Uncertainty](06-engineering-with-uncertainty.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/01-foundations-of-intelligence.ipynb){ download } · Use the exercise under **Lecture 01**.

## Before you begin

- No AI background required
- Comfort reading simple Python
- Basic algebra

## Why this chapter exists

Follow a lift report from the rider's words to a dispatch action. See which part of the system understood enough to help and where it lost a crucial detail.

## Two queues, two kinds of success

Priya receives ‘Lift failed again, at North Gate.’ The same wording can mean a functioning lift has a recurring fault or that a passenger is currently stuck. Which decision is the system supposed to help her make?

Split the task into identifying the asset, estimating the situation, and deciding who owns the response. A summary can be accurate while the dispatch outcome is wrong. Measure time to the right responder and count missed urgent cases before judging the system by how well it writes.

## Learning objectives

- Separate the input representation from the dispatch action.
- Find where a word-based filter loses a correction.
- Compare routes with a dispatcher's labels.

!!! note "Enduring principle"
    Judge a system by the actions it takes under the information and constraints it has.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Incident report</li><li>Represent symptoms</li><li>Decide severity</li><li>Route to an owner</li></ol>

## Core concepts

### Goal-Directed Behavior

Start with the job the dispatcher needs done. For a lift report, the goal is to send the right staff to the right place in time. A clear-sounding explanation matters only insofar as it helps someone choose or confirm a route.

[Review Goal-Directed Behavior](../../concepts/cards/goal-directed-behavior.md)

### Rational Agents

In AI, a rational agent chooses an action using what it knows and what it is trying to achieve. If a recent inspection says the lift works but a new report says passengers are stuck, asking someone to verify the new report is an action with a purpose.

[Review Rational Agents](../../concepts/cards/rational-agents.md)

### Bounded Rationality

A dispatcher has limited information and time. Waiting for perfect evidence could delay help. This is bounded rationality: make a reasonable choice with the time, observations, and resources available. Record the uncertainty so the next person can act on it.

[Review Bounded Rationality](../../concepts/cards/bounded-rationality.md)

### Capability Decomposition

Break the job into recognizing a report, extracting the station and status, choosing a queue, and recording the choice. Test them separately. If the system identifies the wrong station, a better routing rule still sends help to the wrong place.

[Review Capability Decomposition](../../concepts/cards/capability-decomposition.md)

### Feedback

A completed inspection gives the next observation. Feed its verified result back into the report record. A dispatcher who can see 'working, verified at 02:11' can distinguish a correction from a new outage at 02:30.

[Review Feedback](../../concepts/cards/feedback.md)

## Worked example

**Situation:** Priya needs to triage a lift report and a correction from North Pier.

**Baseline:** Send a report to inspection whenever its words contain outage.

**Application:** Convert each report to a set of words and compare its computed route with a dispatcher’s label. The correction goes to inspection even though the lift is working.

**Test cases:** An outage, a negated outage, and a routine schedule question.

**Measurement:** Count correct routes and inspect the false alarm on the correction separately.

**Design question:** What evidence should the input retain so a correction can be handled correctly?

<figure class="lecture-figure" markdown="1">

![Both reports contain the word outage. The second says there is no outage. Follow the word into the representation to see where the meaning disappears.](../../assets/illustrations/foundations-01.png)

<figcaption>Both reports contain the word outage. The second says there is no outage. Follow the word into the representation to see where the meaning disappears.</figcaption>
</figure>

### Trace one ticket from words to an action

At 2 a.m., Priya receives “Lift outage at North Pier.” Her job is to decide who should look at the report first. Before writing a classifier, she defines two actions: inspect the lift report or send it to the ordinary queue. Both are reversible internal routes.

The baseline program keeps a set of words from the report and checks whether it contains “outage.” That check returns true. “No outage; lift working” also contains “outage.” The rule makes the same choice because converting the report to a set discarded word order and negation. A polished explanation produced afterward cannot recover information the rule never used.

Priya asks a dispatcher to label a small sample from the queue, including a positive report, a correction, and a message with no status. Then she compares the program’s action with those decisions. Keep corrections visible as a separate group. If they are rare, an overall score can look good even when staff stop trusting the system's handling of corrections.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
import re

def route(report):
    words = set(re.findall(r"[a-z]+", report.lower()))
    return "inspect" if "outage" in words else "ordinary queue"

reports = [
    ("Lift outage at North Pier", "inspect"),
    ("No outage; lift working", "ordinary queue"),
]
for text, expected in reports:
    print(f"{text} -> {route(text)} (dispatcher: {expected})")
assert route(reports[1][0]) != reports[1][1]
```

## Engineering practice

Add an all-clear and a routine message. Predict the routes, then compare them with the dispatcher's labels.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/01-foundations-of-intelligence.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 1.1](../../labs/0101-what-intelligence-means.md) for the local commands and test scaffold.

## Knowledge check

1. What action does the baseline choose for a report containing outage?
2. Why is the correction misrouted?
3. What simple baseline should a replacement beat?

??? question "Answer guidance"
    1. It routes the report to inspection.
    2. The word set lost negation.
    3. Use the fixed keyword rule and compare on the same labeled reports.

## Failure clinic

**Diagnosis exercise:** Why is the correction misrouted?

??? question "Diagnosis guidance"
    The word set lost negation.

Send another correction such as “Outage resolved; lift back in service.” Inspect the word set before inspecting the queue. Add an outage report that lacks the word “outage” to check the other kind of error.

## Architecture lens

Keep the raw report available to the dispatcher alongside the suggested queue. Record which rule fired and let the dispatcher correct the route. Save that correction as a labeled example for the next evaluation.

## Evolution lens

A learned classifier can use word order and context where the example's word set cannot. Keep the keyword rule as a baseline so you can quantify the gain on reports the more complex model did not see during training.

## Mastery question

How would you test whether a better text model actually helps Priya?

??? tip "Compare your answer"
    Use the same labeled reports to compare both routes. Report performance on outages, corrections, and routine messages separately. Measure how many genuine outages wait in the ordinary queue.

## Evidence and further study

- Russell & Norvig — Artificial Intelligence: A Modern Approach
- Sutton & Barto — Reinforcement Learning: An Introduction

## Continue

[Course outline](index.md#course-outline){ .study-overview } · [From Symbols to Statistics →](02-from-symbols-to-statistics.md)
{: .study-directions .study-directions--footer }
