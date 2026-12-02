# 1.2 — From Symbols to Statistics

<p class="study-position" data-course="01-foundations-of-intelligence" data-lecture="02-from-symbols-to-statistics.md">Goals and representations · Lecture 2 of 6</p>

[← What Intelligence Means](01-what-intelligence-means.md) · [Course outline](index.md#course-outline){ .study-overview } · [Search, Planning, and Decisions →](03-search-planning-and-decisions.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Goals and representations**

    - [What Intelligence Means](01-what-intelligence-means.md)
    - **From Symbols to Statistics** (current)

    **Search and mathematics**

    - [Search, Planning, and Decisions](03-search-planning-and-decisions.md)
    - [The Mathematics Engineers Need](04-the-mathematics-engineers-need.md)

    **Learning and decisions**

    - [Learning and Generalization](05-learning-and-generalization.md)
    - [Engineering with Uncertainty](06-engineering-with-uncertainty.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/01-foundations-of-intelligence.ipynb){ download } · Use the exercise under **Lecture 02**.

## Before you begin

- No AI background required
- Comfort reading simple Python
- Basic algebra

## Why this chapter exists

Compare a keyword rule with a rule that uses a verified passenger status. See where a learned model could help and what its output would need to establish.

## Keep the rule the dispatcher can defend

A sensor reports that a passenger is trapped. A second report mentions a lift that has been ‘temperamental’. Priya can explain an immediate dispatch for the first case. The second case has many historical variations.

A hard rule is appropriate for the verified emergency because the consequence is clear. A learned classifier can rank ambiguous language for review. Keeping those decisions in separate layers also makes it possible to tell whether a bad outcome came from the policy or the estimate.

## Learning objectives

- Compare keyword and verified-status rules on the same reports.
- Handle an unknown status explicitly.
- Identify which decisions need a verified fact.

!!! note "Enduring principle"
    Separate the evidence you can establish from the action you take on it.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Incident wording</li><li>Rule match or learned features</li><li>Compare routes on ambiguous cases</li></ol>

## Core concepts

### Symbolic Ai

In symbolic AI, software manipulates explicit objects such as a station, a lift, or a verified status. A rule can say 'send a trapped passenger report to priority.' When the rule fires, someone can inspect the facts that triggered it.

[Review Symbolic Ai](../../concepts/cards/symbolic-ai.md)

### Expert Systems

An expert system packages a set of rules that reflect a domain specialist's judgment. A transit team can write rules for emergency and routine reports. It must also agree which rule wins if several apply and what to do when no rule applies.

[Review Expert Systems](../../concepts/cards/expert-systems.md)

### Knowledge Representation

How you store a fact changes the decisions you can make. A boolean with a default of false merges 'confirmed no passenger trapped' with 'we have yet to check.' Giving unknown its own state keeps those two cases distinct.

[Review Knowledge Representation](../../concepts/cards/knowledge-representation.md)

### Statistical Learning

Where rules for interpreting prose become hard to list, learn a scoring function from labeled examples. An extractor can learn that 'can't get out of the lift' is evidence of a trapped passenger. Compare it on held-out reports before letting that estimate influence a queue.

[Review Statistical Learning](../../concepts/cards/statistical-learning.md)

### Deep Learning

Deep learning composes many trainable transformations to make representations useful for a task. A language model can account for the words around 'urgent.' A dispatcher still needs measured error rates and a policy for deciding what happens after a model makes a mistake.

[Review Deep Learning](../../concepts/cards/deep-learning.md)

## Worked example

**Situation:** One rider asks an urgent schedule question and another reports a trapped passenger.

**Baseline:** Send any report with the word urgent to priority.

**Application:** Use a separately verified passenger status. A true value goes to priority, false goes to routine, and unknown goes to review.

**Test cases:** A routine message with urgent, an emergency without it, and a report with unknown status.

**Measurement:** Compare the computed queue against the dispatcher’s queue for each case.

**Design question:** Who establishes passenger status, and what should happen before it is verified?

<figure class="lecture-figure" markdown="1">

![The keyword rule is wrong on both examples. The verified passenger field changes the decision, provided someone can establish that field reliably.](../../assets/illustrations/foundations-02.png)

<figcaption>The keyword rule is wrong on both examples. The verified passenger field changes the decision, provided someone can establish that field reliably.</figcaption>
</figure>

### Compare two rules on the same reports

The old rule sends anything containing “urgent” straight to the priority queue. A rider uses the word to ask about a future schedule. Another rider writes “Passenger trapped in lift” without using it. The first request gets priority and the second waits.

Now give the dispatcher an explicit field called passenger_trapped. This fixture assumes a person or a reliable source has established it. If true, select priority. If false, use routine. If the value is unknown, ask a person to check. Unknown needs its own state in the data.

The first rule consumes words that can be written for many reasons. The second consumes a fact that needs a trustworthy source. A learned classifier could estimate the fact from a message, but that estimate would need testing on examples it didn't train on. Evaluate extraction separately from the rule that turns it into an action.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
def keyword_route(text):
    return "priority" if "urgent" in text.lower() else "routine"

def verified_route(passenger_trapped):
    if passenger_trapped is None:
        return "review"
    return "priority" if passenger_trapped else "routine"

cases = [("Urgent schedule question", False),
         ("Passenger trapped in lift", True),
         ("Lift stopped; status unknown", None)]
for text, passenger_trapped in cases:
    print(text, keyword_route(text), verified_route(passenger_trapped))
assert verified_route(None) == "review"
```

## Engineering practice

Add a report with unknown passenger status. Predict its queue and explain who verifies it before dispatch.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/01-foundations-of-intelligence.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 1.2](../../labs/0102-from-symbols-to-statistics.md) for the local commands and test scaffold.

## Knowledge check

1. What field controls the second rule?
2. What happens when the field is unknown?
3. How do you test a learned replacement fairly?

??? question "Answer guidance"
    1. Verified passenger status.
    2. Send it to a person for review.
    3. Evaluate on held-out reports and measure field extraction and final routing separately.

## Failure clinic

**Diagnosis exercise:** What happens when the field is unknown?

??? question "Diagnosis guidance"
    Send it to a person for review.

Log the status that actually reached the rule. If an unknown report went to the ordinary queue, check whether a form, database default, or extractor silently turned unknown into false.

## Architecture lens

Store passenger status as true, false, or unknown and attach the source and time of the verification. Put the queue rule in its own function so you can test it without evaluating a model or reading a live report.

## Evolution lens

A learned model can propose passenger status from new phrasings. A deterministic rule can still govern which actions follow. Keep the checks separate so you know whether a bad route came from reading the report or applying dispatch policy.

## Mastery question

Two components disagree on status. What would you show a reviewer?

??? tip "Compare your answer"
    Show the original report, both proposed statuses, and any timestamped verification. Let the reviewer resolve the disagreement and record the confirmed status so future tests can reproduce the case.

## Evidence and further study

- Russell & Norvig — Artificial Intelligence: A Modern Approach
- Sutton & Barto — Reinforcement Learning: An Introduction

## Continue

[← What Intelligence Means](01-what-intelligence-means.md) · [Course outline](index.md#course-outline){ .study-overview } · [Search, Planning, and Decisions →](03-search-planning-and-decisions.md)
{: .study-directions .study-directions--footer }
