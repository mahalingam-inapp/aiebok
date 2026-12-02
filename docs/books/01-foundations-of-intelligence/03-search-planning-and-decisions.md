# 1.3 — Search, Planning, and Decisions

<p class="study-position" data-course="01-foundations-of-intelligence" data-lecture="03-search-planning-and-decisions.md">Search and mathematics · Lecture 3 of 6</p>

[← From Symbols to Statistics](02-from-symbols-to-statistics.md) · [Course outline](index.md#course-outline){ .study-overview } · [The Mathematics Engineers Need →](04-the-mathematics-engineers-need.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Goals and representations**

    - [What Intelligence Means](01-what-intelligence-means.md)
    - [From Symbols to Statistics](02-from-symbols-to-statistics.md)

    **Search and mathematics**

    - **Search, Planning, and Decisions** (current)
    - [The Mathematics Engineers Need](04-the-mathematics-engineers-need.md)

    **Learning and decisions**

    - [Learning and Generalization](05-learning-and-generalization.md)
    - [Engineering with Uncertainty](06-engineering-with-uncertainty.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/01-foundations-of-intelligence.ipynb){ download } · Use the exercise under **Lecture 03**.

## Before you begin

- No AI background required
- Comfort reading simple Python
- Basic algebra

## Why this chapter exists

Draw a station as a graph. Calculate the fastest route and see how a locked gate changes the answer.

## Draw the station before choosing a route

The shortest walking route to a working lift uses a gate locked after midnight. A noticeably longer route stays accessible. Priya must update the rider before asking maintenance for a repair estimate.

Represent gates and locks as constraints in the state graph. If a route search receives only distance, it can return an unusable route with a perfect distance score. Test the route on a changed lock state before comparing the search algorithms.

## Learning objectives

- Draw a weighted graph with one blocked edge.
- Distinguish the fewest moves from the fewest minutes.
- Trace the queue used by Dijkstra's algorithm.

!!! note "Enduring principle"
    An optimal route depends on which moves are allowed and what the search measures.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Entrance</li><li>Remove the locked gate</li><li>Expand by lowest known cost</li><li>Return the fastest allowed route</li></ol>

## Core concepts

### State Spaces

Write down the locations and moves the planner can represent. With a fixed station snapshot, one state is the rider's current location. A walkable corridor connects that state to another and has a travel time. If the rider's access changes the allowed moves, include it in the search input.

[Review State Spaces](../../concepts/cards/state-spaces.md)

### Breadth-First Search

Breadth-first search uses a first-in, first-out queue. It visits all places one edge away, then places two edges away, and so on. That gives the fewest edges. In this station, edges take different amounts of time, so the first two-edge route can lose to a three-edge route.

[Review Breadth-First Search](../../concepts/cards/breadth-first-search.md)

### A*

A* orders a candidate by minutes already paid plus an estimate of minutes still needed. Set the estimate to zero and the cost ordering reduces to Dijkstra's. A graph search that uses a consistent estimate can treat a node as settled when it first removes it from the queue.

[Review A*](../../concepts/cards/a.md)

### Heuristics

For shortest-path search, a useful heuristic is a lower bound on the remaining cost. Straight-line distance divided by a credible upper bound on walking speed can give such a bound under the right assumptions. A guess of five minutes where a shortcut takes two can push the true shortest route behind a more expensive one.

[Review Heuristics](../../concepts/cards/heuristics.md)

### Planning

A route is a plan whose actions each have a precondition. Entering Gate requires it to be open. Check those preconditions against a current snapshot before telling the rider to move. When a closure changes the snapshot, recompute from the rider's current location.

[Review Planning](../../concepts/cards/planning.md)

## Worked example

**Situation:** A rider is at Entrance. The Gate route is locked after midnight.

**Baseline:** Choose the route with the fewest open edges.

**Application:** Search the same permitted graph by total minutes. Ramp–Passage remains open and costs 10 minutes compared with Detour’s 12.

**Test cases:** Gate open, Gate locked, and all routes closed.

**Measurement:** Report chosen path, hop count, minutes, and whether any edge was locked.

**Design question:** Why would an implementation that minimizes hops choose the slower route after midnight?

<figure class="lecture-figure" markdown="1">

![Gate takes 6 minutes when open. After it closes, Ramp–Passage takes 10 minutes and the two-edge Detour takes 12.](../../assets/illustrations/foundations-03.png)

<figcaption>Gate takes 6 minutes when open. After it closes, Ramp–Passage takes 10 minutes and the two-edge Detour takes 12.</figcaption>
</figure>

### Walk the map before running the search

Stand at Entrance and list the routes. Through Gate takes 4 + 2 = 6 minutes. Through Ramp and Passage takes 3 + 4 + 3 = 10 minutes. Through Detour takes 5 + 7 = 12 minutes. Each place is a node and each walkable connection is an edge with a cost in minutes.

When Gate is locked, remove that route from the allowed graph before comparing distances. Two routes remain. A search that minimizes edges prefers Detour, which has two. The ramp route has three edges and is two minutes faster. Breadth-first search minimizes the number of edges. That also minimizes total cost when all edges have the same cost.

The example orders candidates by cost already paid. This is Dijkstra's method. Keep the best known cost for each location. When the cheapest pending location is the destination, that cost is final because further extensions have nonnegative cost. A* also uses an estimate of remaining cost.

Run the closed-gate case by hand. The first candidates are Ramp at 3 minutes and Detour at 5. Visiting Ramp adds Passage at 7. Visiting Detour adds Lift at 12. When Passage is visited, it offers a better cost for Lift, 10. Lift at 10 is now the cheapest candidate, so the search can stop.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
from heapq import heappop, heappush

def shortest(graph, start, goal):
    queue = [(0, (start,))]
    best = {start: 0}
    while queue:
        minutes, path = heappop(queue)
        place = path[-1]
        if minutes != best[place]:
            continue
        if place == goal:
            return minutes, path
        for step, cost in graph.get(place, ()):
            candidate = minutes + cost
            if step not in best or candidate < best[step]:
                best[step] = candidate
                heappush(queue, (candidate, (*path, step)))
    return None

graph = {
    "Entrance": [("Gate", 4), ("Ramp", 3), ("Detour", 5)],
    "Gate": [("Lift", 2)], "Ramp": [("Passage", 4)],
    "Passage": [("Lift", 3)], "Detour": [("Lift", 7)],
}
assert shortest(graph, "Entrance", "Lift") == (6, ("Entrance", "Gate", "Lift"))
closed = {**graph, "Entrance": [edge for edge in graph["Entrance"] if edge[0] != "Gate"]}
result = shortest(closed, "Entrance", "Lift")
assert result == (10, ("Entrance", "Ramp", "Passage", "Lift"))
assert shortest({}, "Entrance", "Lift") is None
print("Gate closed:", result)
```

## Engineering practice

Keep the gate locked and lower the Detour travel time to 9 minutes. Predict and check the chosen route. Compare hop count with travel time.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/01-foundations-of-intelligence.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 1.3](../../labs/0103-search-planning-and-decisions.md) for the local commands and test scaffold.

## Knowledge check

1. Which route wins when the gate is locked and minutes are the objective?
2. Why does the shortest-hop route differ?
3. What result should a disconnected graph return?

??? question "Answer guidance"
    1. Ramp–Passage, at 10 minutes.
    2. Detour has fewer edges but a larger total cost.
    3. No route, so the caller can seek an alternative.

## Failure clinic

**Diagnosis exercise:** Why does the shortest-hop route differ?

??? question "Diagnosis guidance"
    Detour has fewer edges but a larger total cost.

If the result crosses Gate after midnight, inspect the graph actually passed into the search. Test the same request under two closure states before changing the algorithm. If the route is open but slower, check that the priority queue orders by accumulated minutes.

## Architecture lens

Store the station graph separately from the closure feed. Construct a graph of allowed moves from both sources for each request. Return the route, travel time, and snapshot time, or give the dispatcher a specific no-route result.

## Evolution lens

The demo plans on a fixed snapshot. If crossing times change during the trip, the search needs to represent when an edge is reached or recompute after new observations. Begin with a fresh snapshot and check whether that is adequate for the station.

## Mastery question

Suppose the ramp becomes unavailable at 00:05. What happens to a route issued at 00:04?

??? tip "Compare your answer"
    Check when the rider will reach the ramp and what information was available at planning time. On this map, the open detour takes 12 minutes. Replan from the rider's actual location if they have already started.

## Evidence and further study

- Russell & Norvig — Artificial Intelligence: A Modern Approach
- Sutton & Barto — Reinforcement Learning: An Introduction

## Continue

[← From Symbols to Statistics](02-from-symbols-to-statistics.md) · [Course outline](index.md#course-outline){ .study-overview } · [The Mathematics Engineers Need →](04-the-mathematics-engineers-need.md)
{: .study-directions .study-directions--footer }
