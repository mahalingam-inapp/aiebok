# 7.1 — Reasoning as Search

<p class="study-position" data-course="07-reasoning-and-tool-use" data-lecture="01-reasoning-as-search.md">Search and planning · Lecture 1 of 6</p>

[Course outline](index.md#course-outline){ .study-overview } · [Planning →](02-planning.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Search and planning**

    - **Reasoning as Search** (current)
    - [Planning](02-planning.md)

    **Verification and tool contracts**

    - [Verification and Critique](03-verification-and-critique.md)
    - [Tools as Capability Boundaries](04-tools-as-capability-boundaries.md)

    **Integrations and reasoning cost**

    - [MCP and Integration Protocols](05-mcp-and-integration-protocols.md)
    - [Reasoning-System Economics](06-reasoning-system-economics.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/07-reasoning-and-tool-use.ipynb){ download } · Use the exercise under **Lecture 01**.

## Before you begin

- Courses 01 and 04–06 or equivalent experience
- Search and planning
- Typed software interfaces

## Why this chapter exists

Separate recall from deliberate search and study decomposition, candidate generation, backtracking, and stopping.

## Search only where choices change the outcome

One address has two parcel candidates. Another has exactly one registered parcel. Treating both as a large search slows the common case.

Use deterministic lookup for unique matches. Reserve a bounded candidate search for ambiguous inputs and score candidates using evidence the clerk can independently inspect.

!!! note "Enduring principle"
    Additional inference helps when the task benefits from exploring and rejecting alternatives.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Initial state and goal</li><li>Search an allowed space</li><li>Return a path or stop at budget</li></ol>

## Core concepts

### Decomposition

Decomposition breaks complex tasks into subtasks with clearer stopping criteria and verifiable intermediate results. It enables parallel work and localized retries. See the [Decomposition concept card](../../concepts/cards/decomposition.md).

**Example:** Research splits into search, read, synthesize, and cite—each subtask has its own eval.

**Evidence of understanding:** Compare success rate on compound tasks with monolithic prompts versus explicit decomposition.

### Search

Search explores a space of partial solutions—plans, code candidates, tool sequences—guided by heuristics and budgets. Inference-time search trades compute for accuracy. See the [Search concept card](../../concepts/cards/search.md).

**Example:** Tree-of-thought explores multiple math solution paths before committing to an answer.

**Evidence of understanding:** Plot accuracy versus number of nodes expanded with a fixed timeout.

### Backtracking

Backtracking abandons partial solutions that fail constraints and returns to earlier choices. Essential when early greedy decisions lock in errors. See the [Backtracking concept card](../../concepts/cards/backtracking.md).

**Example:** If tool call returns 404, backtrack to alternate query formulation instead of hallucinating data.

**Evidence of understanding:** Log backtrack events and measure recovery rate on injected tool failures.

### Heuristics

Heuristics estimate remaining cost or promise of partial solutions to guide search toward promising branches. Good heuristics cut compute; bad ones waste it or break optimality guarantees. See the [Heuristics concept card](../../concepts/cards/heuristics.md).

**Example:** Manhattan distance guides grid navigation; an overestimated heuristic can make A* suboptimal or incomplete.

**Evidence of understanding:** Measure nodes expanded with and without the heuristic on ten random maps and report the speedup ratio.

### Termination

Termination criteria stop search, agent loops, or generation when goals are met, budgets exhausted, or progress stalls. Without them, systems loop indefinitely. See the [Termination concept card](../../concepts/cards/termination.md).

**Example:** Stop after five tool calls, success, or three consecutive no-progress iterations.

**Evidence of understanding:** Verify 100% of test runs halt within max_steps and document stop reason distribution.

## Worked example

**Situation:** A research workflow must plan, call tools, and reject unsupported conclusions when answering whether a policy change affects remote workers in two countries.

**Baseline:** Single-shot model answer from parametric memory—confident but unsourced.

**Application:** Decompose question into sub-queries, search policy state space with explicit backtracking when evidence conflicts, terminate when support threshold met or budget exhausted.

**Test cases:** (1) Normal: both countries covered in one doc. (2) Boundary: evidence only for one country. (3) Adversarial: contradictory paragraphs requiring branch exploration.

**Measurement:** Answer accuracy vs search nodes expanded; unsupported claim rate.

**Design question:** What stopping rule prevents infinite refinement loops on ambiguous policy text?

## Worked walkthrough

### Make an unfinished search return an honest result

A researcher must compare the current deadlines in two policy sources. The state records which sources have been inspected, the dates found, and open contradictions. Reading another permitted source creates a new state and consumes one action. If the first source is old, backtrack and keep searching for a current revision until the budget is spent.

A heuristic can prioritize recent documents or a source named in the request. That orders work and does not establish which source is authoritative. Keep a verifier that checks date and scope before accepting a result. In the demonstration, the expansion count measures attempted choices, not solved cases. A queue with work left at the limit is unfinished evidence.

Define a termination rule for success, time or action limits, and unavailable evidence. Show the operator what was confirmed and which facts remain open. Compare a single-pass rule and bounded search on the same easy and contradictory cases before increasing the budget.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
states = [("start", ["search US", "search CA"]), ("search US", ["merge"]), ("search CA", ["merge"])]
budget = 3
expanded = 0
agenda = ["start"]
while agenda and expanded < budget:
    node = agenda.pop(0)
    expanded += 1
    next_nodes = dict(states).get(node, [])
    agenda.extend(next_nodes)
print({"expanded": expanded, "remaining": agenda})
```

## Engineering practice

Run the bounded-search example at the supplied budget and a smaller one. Record what was expanded, what remains, and how you would distinguish partial progress from success.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/07-reasoning-and-tool-use.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 7.1](../../labs/0701-reasoning-as-search.md) for the local commands and test scaffold.

## Knowledge check

1. A researcher can follow only three evidence links. What should count toward the budget?
2. What should the workflow do when none of those links resolves the question?
3. What two cases would reveal whether branching helps?

??? question "Answer guidance"
    1. Count each attempted expansion or tool call according to the stated contract.
    2. Return the best verified partial evidence or an explicit unresolved result.
    3. Compare an easy case answered by the first source and a case with conflicting or incomplete first evidence.

## Failure clinic

**Diagnosis exercise:** What should the workflow do when none of those links resolves the question?

??? question "Diagnosis guidance"
    Return the best verified partial evidence or an explicit unresolved result.

## Evidence and further study

- Yao et al. — ReAct
- Primary protocol specifications for the tool interfaces studied

## Continue

[Course outline](index.md#course-outline){ .study-overview } · [Planning →](02-planning.md)
{: .study-directions .study-directions--footer }
