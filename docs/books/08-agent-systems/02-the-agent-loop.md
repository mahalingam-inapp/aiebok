# 8.2 — The Agent Loop

<p class="study-position" data-course="08-agent-systems" data-lecture="02-the-agent-loop.md">Workflows and agent loops · Lecture 2 of 6</p>

[← Agent or Workflow?](01-agent-or-workflow.md) · [Course outline](index.md#course-outline){ .study-overview } · [Agent Memory and Recovery →](03-agent-memory-and-recovery.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Workflows and agent loops**

    - [Agent or Workflow?](01-agent-or-workflow.md)
    - **The Agent Loop** (current)

    **Recovery and patterns**

    - [Agent Memory and Recovery](03-agent-memory-and-recovery.md)
    - [Agent Patterns](04-agent-patterns.md)

    **Coordination and operations**

    - [Multi-Agent Systems](05-multi-agent-systems.md)
    - [Operating Long-Running Agents](06-operating-long-running-agents.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/08-agent-systems.ipynb){ download } · Use the exercise under **Lecture 02**.

## Before you begin

- Courses 05–07 or equivalent experience
- State machines
- Tools and evaluation

## Why this chapter exists

Connect goal, state, planning, action, observation, reflection, and termination into a bounded state machine.

## A loop that stops early is often the right result

The scheduler has exhausted its candidate slots and considers asking a calendar tool again despite unchanged inputs.

Make progress observable and set a stopping condition tied to budget and evidence. A stop with an explanation and a next action gives Lena something to work with. Repetition without new state gives her a delay.

!!! note "Enduring principle"
    An agent loop without explicit state and stopping rules is an unreliable retry loop.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>State and goal</li><li>Select an allowed action</li><li>Observe result</li><li>Continue or stop</li></ol>

## Core concepts

### Plan-Act-Observe

Plan–act–observe separates choosing the next action, executing it, and recording observations that update state. See the [Plan-Act-Observe concept card](../../concepts/cards/plan-act-observe.md).

**Example:** Agent plans 'create draft', executes, observes 'draft id=7', then plans verification instead of repeating creation.

**Evidence of understanding:** Log each cycle and show observations change subsequent plans, not identical repeats.

### State

State captures variables the system believes true at a point in execution—inventory, user intent, pending approvals. Explicit state enables recovery and verification. See the [State concept card](../../concepts/cards/state.md).

**Example:** Agent state tracks current_step, artifacts_created, and budget_remaining across turns.

**Evidence of understanding:** Serialize and deserialize state; resume mid-run and verify identical next action.

### Reflection

Reflection lets agents critique recent actions and adjust strategy—retry, replan, or escalate. Without reflection, loops repeat the same failing action. See the [Reflection concept card](../../concepts/cards/reflection.md).

**Example:** After tool 403, reflect and switch to read-only search instead of retrying delete.

**Evidence of understanding:** Count reflection-triggered strategy changes versus blind retries on failure injection suite.

### Termination

Termination criteria stop search, agent loops, or generation when goals are met, budgets exhausted, or progress stalls. Without them, systems loop indefinitely. See the [Termination concept card](../../concepts/cards/termination.md).

**Example:** Stop after five tool calls, success, or three consecutive no-progress iterations.

**Evidence of understanding:** Verify 100% of test runs halt within max_steps and document stop reason distribution.

### Budgets

Budgets cap tokens, tool calls, wall time, or dollars per task or session. Hard budgets prevent runaway agents and make economics predictable. See the [Budgets concept card](../../concepts/cards/budgets.md).

**Example:** A research agent stops after $0.50 API spend or ten tool calls, whichever comes first.

**Evidence of understanding:** Verify 100% of runs respect budget caps in stress tests with tempting infinite loops.

## Worked example

**Situation:** The onboarding agent runs plan-act-observe cycles but previously spiraled on repeated failed API calls.

**Baseline:** while True loop calling model until success—no termination budget.

**Application:** Implement bounded state machine: goal, step counter, max attempts, reflection on failure, explicit termination states; log observations each cycle.

**Test cases:** (1) Normal: three-step plan completes. (2) Boundary: hits max attempts exactly. (3) Adversarial: tool returns success but wrong employee ID.

**Measurement:** Steps to completion, loop termination compliance, false-success detection rate.

**Design question:** Which state variable prevents an unreliable retry loop masquerading as an agent?

## Worked walkthrough

### Give each turn a verifiable state transition

Start with the goal, an empty observation list, and a budget of three actions. The loop chooses an allowed operation, persists the result, and checks the new state against the goal. Spending all three actions is possible even if no goal check passes. Use different outcomes for goal reached, needs review, and budget exhausted.

In the fixture, the completion condition is tied to the third observed step. Lower the budget to two and predict the result before running. The loop stops with a partial history and no goal completion. In a real application, replace the step-count stand-in with an invariant, such as a requested record exists with the expected revision.

A retry is appropriate for a known transient condition while time and attempts remain. If a permission check fails, the next action is to pause or ask for the missing approval. Store a reason for each transition so an operator can see whether repeated attempts came from policy, missing information, or an unreliable dependency.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
state = {"step": 0, "observations": [], "done": False, "budget": 3}
while not state["done"] and state["step"] < state["budget"]:
    state["step"] += 1
    obs = f"obs-{state['step']}"
    state["observations"].append(obs)
    state["done"] = state["step"] == 3
print(state)
```

## Engineering practice

Run the loop with its original budget and then with a smaller budget. Make the completion status distinguish goal reached from budget spent.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/08-agent-systems.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 8.2](../../labs/0802-the-agent-loop.md) for the local commands and test scaffold.

## Knowledge check

1. The loop has budget three. May it take a fourth action after three failures?
2. A tool denies an action because approval is missing. When is retry appropriate?
3. Which fields let an operator distinguish success from budget exhaustion?

??? question "Answer guidance"
    1. No. End with a resource-limit result and a fallback.
    2. Only when the missing approval has been supplied and verified.
    3. Record the goal status, the number of attempts, and a distinct termination reason.

## Failure clinic

**Diagnosis exercise:** A tool denies an action because approval is missing. When is retry appropriate?

??? question "Diagnosis guidance"
    Only when the missing approval has been supplied and verified.

## Evidence and further study

- Primary papers for the selected agent pattern
- Distributed-systems references for durable execution and idempotency

## Continue

[← Agent or Workflow?](01-agent-or-workflow.md) · [Course outline](index.md#course-outline){ .study-overview } · [Agent Memory and Recovery →](03-agent-memory-and-recovery.md)
{: .study-directions .study-directions--footer }
