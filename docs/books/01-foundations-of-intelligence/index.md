# Foundations of Intelligence

Technical course 01 · 3 sections · 6 lectures · 10–12 hours of lecture and practice time, plus the project

Understand intelligence as search, learning, representation, decision-making, and feedback before studying language models.

[Start the first lecture](01-what-intelligence-means.md){ .md-button .md-button--primary .study-start data-course="01-foundations-of-intelligence" }
[Download the course notebook](../../assets/notebooks/01-foundations-of-intelligence.ipynb){ .md-button download }

## Practice case · The alarms at 2 a.m.

Priya is the overnight dispatcher for a regional transit agency. Last Friday, two reports about an elevator outage went into a low-priority queue. A separate report sounded urgent because it was written in all caps. The operations lead wants a smarter dispatcher. Priya wants disabled riders to reach a working station and wants the on-call engineer to receive fewer false alarms.

This fictional case continues through the lectures.

For a documented comparison, read [What changed for customer support workers](../../casebook/support-assistants.md).

## Entry prerequisites

- No AI background required
- Comfort reading simple Python
- Basic algebra

## Course outline

### Goals and representations

- [01 · What Intelligence Means](01-what-intelligence-means.md){ .study-lecture data-lecture="01-what-intelligence-means.md" }
- [02 · From Symbols to Statistics](02-from-symbols-to-statistics.md){ .study-lecture data-lecture="02-from-symbols-to-statistics.md" }

**Checkpoint**

Write a support-routing goal and identify an example where a fixed keyword rule misroutes a request.

??? success "Compare your answer"
    Use a queue decision as the goal. The word outage appears in both the outage report and the all-clear, so the keyword rule routes both to inspection.

### Search and mathematics

- [03 · Search, Planning, and Decisions](03-search-planning-and-decisions.md){ .study-lecture data-lecture="03-search-planning-and-decisions.md" }
- [04 · The Mathematics Engineers Need](04-the-mathematics-engineers-need.md){ .study-lecture data-lecture="04-the-mathematics-engineers-need.md" }

**Checkpoint**

Trace BFS and A* on the same grid. Record both path length and states expanded.

??? success "Compare your answer"
    On the supplied grid, both paths take seven moves. BFS expands 18 states and A* expands 16. Equal path length does not require the same sequence of cells.

### Learning and decisions

- [05 · Learning and Generalization](05-learning-and-generalization.md){ .study-lecture data-lecture="05-learning-and-generalization.md" }
- [06 · Engineering with Uncertainty](06-engineering-with-uncertainty.md){ .study-lecture data-lecture="06-engineering-with-uncertainty.md" }

**Checkpoint**

Assign separate costs to a wrong route and a human review. Specify when review becomes cheaper.

??? success "Compare your answer"
    At cutoff 0.70 the fixture misses one urgent report, costing 20. If a timely, accurate review of that report costs less than 20, review can reduce the cost of that miss.

## Notebook workshop

Run both searches on the supplied grid. Compare their path lengths and the number of expanded states. To extend the exercise, add a wall outside the start and goal and check whether the two returned lengths still agree.

Both searches find a 7-step route on the grid. They can return different routes of that length. On this fixture, BFS expands 18 states and A* expands 16. The notebook includes the workshop and its checks. [Course code sample](../../code-samples/01-search-planning.py) · [Notebook setup](../../labs/notebooks/index.md)

<span id="book-project"></span>

## Course project

### Start here

Use the North Pier examples in Lectures 1–6. Keep three paired cases: a report and its correction, the station with Gate open and locked, and the queue sizes used for fitting and testing. [Download the course notebook](../../assets/notebooks/01-foundations-of-intelligence.ipynb){ download }.

### What to submit

Prepare a short dispatcher handoff. Include the report routes, a station route with its travel time, estimated review times, and a note about which decisions still require a person.

### How to check your work

Identify the correction that fools the keyword rule. Reproduce the 6- and 10-minute station routes, show held-out errors for both review-time predictors, and name a real observation that would change your recommendation.

## Suggested three-week schedule

- **Week 1:** Complete the first section and its checkpoint.
- **Week 2:** Complete the second section and start the project.
- **Week 3:** Complete the final section and the notebook workshop. Evaluate and review the project.

## Self-review

- Compare your lecture and section answers with the supplied guidance.
- Run the notebook workshop and save the output for the original and changed case.
- Use the course project's checks to review your submission. Include a case where your approach fails or needs a handoff.

## Anchor readings

- Russell & Norvig — Artificial Intelligence: A Modern Approach
- Sutton & Barto — Reinforcement Learning: An Introduction

[All courses](../../courses/index.md) · [Learning paths](../../getting-started/learning-paths/index.md)
