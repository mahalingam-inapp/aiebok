# 8.1 — Agent or Workflow?

<p class="study-position" data-course="08-agent-systems" data-lecture="01-agent-or-workflow.md">Workflows and agent loops · Lecture 1 of 6</p>

[Course outline](index.md#course-outline){ .study-overview } · [The Agent Loop →](02-the-agent-loop.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Workflows and agent loops**

    - **Agent or Workflow?** (current)
    - [The Agent Loop](02-the-agent-loop.md)

    **Recovery and patterns**

    - [Agent Memory and Recovery](03-agent-memory-and-recovery.md)
    - [Agent Patterns](04-agent-patterns.md)

    **Coordination and operations**

    - [Multi-Agent Systems](05-multi-agent-systems.md)
    - [Operating Long-Running Agents](06-operating-long-running-agents.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/08-agent-systems.ipynb){ download } · Use the exercise under **Lecture 01**.

## Before you begin

- Courses 05–07 or equivalent experience
- State machines
- Tools and evaluation

## Why this chapter exists

Define agents by goal-directed action selection in a loop and contrast them with deterministic workflows and single tool calls.

## Decide which step needs discretion

The notice period and shift duration are fixed. Finding candidates is ambiguous because volunteers describe availability in natural language.

Use a fixed workflow for constraints and approval. Bound a model-assisted step to interpreting availability and suggesting candidates. Test each transition without requiring a model call.

!!! note "Enduring principle"
    Use the least autonomy that handles the uncertainty in the task.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Bounded request</li><li>Compare fixed steps and replanning</li><li>Choose the simplest adequate control</li></ol>

## Core concepts

### Agency

Agency is goal-directed action selection in a loop—observe, decide, act—rather than a single model call. It implies autonomy bounded by policy, tools, and termination rules. See the [Agency concept card](../../concepts/cards/agency.md).

**Example:** An agent chooses which tool to call next based on observations, unlike a fixed workflow script.

**Evidence of understanding:** Compare task completion on variable inputs between scripted workflow and agent with same tools.

### Workflows

Workflows are deterministic orchestrations with predefined steps, branches, and error handlers. They excel when paths are known and compliance requires repeatability. See the [Workflows concept card](../../concepts/cards/workflows.md).

**Example:** Invoice approval always follows submit → manager → finance with explicit gates.

**Evidence of understanding:** Measure success rate and change failure rate versus agent on identical structured tasks.

### State Machines

State machines model allowed statuses and transitions explicitly, making illegal steps unrepresentable. They clarify where agents pause, resume, or terminate. See the [State Machines concept card](../../concepts/cards/state-machines.md).

**Example:** Ticket automation states: open → pending_approval → resolved with defined transition triggers.

**Evidence of understanding:** Draw state diagram and verify code rejects all undefined transitions in tests.

### Autonomy

Autonomy is how much discretion the system has to choose actions without human approval. More autonomy demands stronger evals, budgets, and rollback. See the [Autonomy concept card](../../concepts/cards/autonomy.md).

**Example:** Auto-closing duplicate tickets is low autonomy; auto-issuing refunds is high and needs gates.

**Evidence of understanding:** Document autonomy level per action type and map each to required approval policy.

### Control

Control mechanisms—approvals, rate limits, tool allowlists— constrain agent behavior within safe envelopes. Control is designed, not emergent from prompts alone. See the [Control concept card](../../concepts/cards/control.md).

**Example:** Payments above $500 require human approval even if the agent recommends proceed.

**Evidence of understanding:** Attempt forbidden actions in red-team tests and verify control layer blocks 100%.

## Worked example

**Situation:** A multi-step task may pause for hours and must resume without repeating side effects. Product wants an "agent" for employee onboarding; ops wants predictable workflows.

**Baseline:** Hard-coded workflow with 12 steps—breaks when vendor API response order changes.

**Application:** Model same onboarding task as deterministic workflow vs goal-directed agent loop; compare failure handling when optional branch appears; document where autonomy earns its cost.

**Test cases:** (1) Normal: happy-path hire with all docs present. (2) Boundary: optional visa check branch. (3) Adversarial: external API returns transient 503 mid-flow.

**Measurement:** Completion rate, recovery steps, human interventions per path; side-effect duplication count (must be zero).

**Design question:** Which onboarding subtask justifies agent autonomy over a workflow state machine?

## Worked walkthrough

### Decide where the sequence is allowed to change

A new employee needs an account, a laptop assignment, and access to a team workspace. When the sequence and its exceptions are known, a workflow can define each step, the required approval, and a pause on a service error. In the fixture, account creation succeeds and laptop assignment is unavailable. Pause with the account step recorded so it can be reused.

Introduce dynamic planning for a specific decision. An unusual laptop request may need a different permitted supplier or a human handoff. Give the planner those options and limit what it can decide. A planner may suggest a revised route, while the execution service validates, authorizes, and records the effect.

Compare fixed and dynamic versions on the same standard and unusual requests. Count correctly completed cases and duplicated effects as well as calls and time. If the fixed version handles the workload and is easier to operate, explicit branches are a defensible design.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
WORKFLOW = ["create_account", "assign_laptop", "grant_access"]
AGENT = {"goal": "complete onboarding", "actions": WORKFLOW, "replans": True}
def run(steps, fail_at=None):
    done = []
    for i, s in enumerate(steps):
        if fail_at == i:
            return done, "paused"
        done.append(s)
    return done, "complete"
print("workflow:", run(WORKFLOW, fail_at=1))
print("agent can resume:", AGENT["replans"])
```

## Engineering practice

Write a state table for the example workflow with a pause branch for a failed service. Give one concrete observation that would require changing the plan after recovery.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/08-agent-systems.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 8.1](../../labs/0801-agent-or-workflow.md) for the local commands and test scaffold.

## Knowledge check

1. An onboarding workflow has three known steps. Where would you start?
2. A required account service is down. What does a useful pause record?
3. What justifies adding dynamic planning?

??? question "Answer guidance"
    1. Start with a fixed workflow and explicit branches.
    2. The next step, what succeeded, and who may resume it.
    3. Evidence that valid cases require changing the order or choosing among tools beyond the scripted branches.

## Failure clinic

**Diagnosis exercise:** A required account service is down. What does a useful pause record?

??? question "Diagnosis guidance"
    The next step, what succeeded, and who may resume it.

## Evidence and further study

- Primary papers for the selected agent pattern
- Distributed-systems references for durable execution and idempotency

## Continue

[Course outline](index.md#course-outline){ .study-overview } · [The Agent Loop →](02-the-agent-loop.md)
{: .study-directions .study-directions--footer }
