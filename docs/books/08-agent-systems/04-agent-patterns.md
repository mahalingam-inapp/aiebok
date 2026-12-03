# 8.4 — Agent Patterns

<p class="study-position" data-course="08-agent-systems" data-lecture="04-agent-patterns.md">Recovery and patterns · Lecture 4 of 6</p>

[← Agent Memory and Recovery](03-agent-memory-and-recovery.md) · [Course outline](index.md#course-outline){ .study-overview } · [Multi-Agent Systems →](05-multi-agent-systems.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Workflows and agent loops**

    - [Agent or Workflow?](01-agent-or-workflow.md)
    - [The Agent Loop](02-the-agent-loop.md)

    **Recovery and patterns**

    - [Agent Memory and Recovery](03-agent-memory-and-recovery.md)
    - **Agent Patterns** (current)

    **Coordination and operations**

    - [Multi-Agent Systems](05-multi-agent-systems.md)
    - [Operating Long-Running Agents](06-operating-long-running-agents.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/08-agent-systems.ipynb){ download } · Use the exercise under **Lecture 04**.

## Before you begin

- Courses 05–07 or equivalent experience
- State machines
- Tools and evaluation

## Why this chapter exists

Apply planner–executor, supervisor–worker, reviewer, evaluator–optimizer, routing, and human-approval patterns.

## A review step protects the moment a draft becomes a commitment

A general-purpose planner suggests a shift swap. It is plausible but violates a commitment to a volunteer made off-platform.

Use a draft–review–publish workflow and make the evidence available at the approval step. The person reviewing the proposal needs to see affected shifts and who will be notified.

!!! note "Enduring principle"
    Patterns trade flexibility for additional state, calls, latency, and failure surfaces.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Complex work</li><li>Choose planner, executor, or reviewer roles</li><li>Validate handoffs</li></ol>

## Core concepts

### Planner-Executor

Planner–executor splits strategic planning from tactical execution, often with different models or prompts. Plans can be validated before expensive actions. See the [Planner-Executor concept card](../../concepts/cards/planner-executor.md).

**Example:** Planner outputs step graph; executor calls tools one step at a time with verification.

**Evidence of understanding:** Measure plan validity rate and end-to-end success versus monolithic agent.

### Supervisor-Worker

Supervisor–worker assigns subtasks to workers and integrates results, adding coordination overhead for parallelizable work. See the [Supervisor-Worker concept card](../../concepts/cards/supervisor-worker.md).

**Example:** Supervisor delegates research subtopics to three workers, then merges citations.

**Evidence of understanding:** Compare wall time and error rate versus single agent with sequential tool calls.

### Reviewer

Reviewer pattern inserts a critique pass before delivery or irreversible actions. Reviewers should use different prompts or models than generators. See the [Reviewer concept card](../../concepts/cards/reviewer.md).

**Example:** Draft email reviewed for PII leakage before send tool invocation.

**Evidence of understanding:** Measure defect catch rate with reviewer on versus off at equal total latency budget.

### Routing

Routing directs requests to models, tools, or strategies by task type, risk, or budget. Routers encode product policy about cheap versus capable paths. See the [Routing concept card](../../concepts/cards/routing.md).

**Example:** Simple FAQs route to small model; compliance questions route to audited large model.

**Evidence of understanding:** Log routing decisions and compare quality and cost versus always-large baseline.

### Approval Gates

Approval gates pause execution until authorized humans confirm high-impact actions. They convert autonomy into supervised autonomy. See the [Approval Gates concept card](../../concepts/cards/approval-gates.md).

**Example:** Production deploy agent waits for manager click before kubectl apply.

**Evidence of understanding:** Verify gate cannot be bypassed via prompt injection or direct tool URL.

## Worked example

**Situation:** Team debates planner–executor vs supervisor–worker patterns for onboarding with compliance review.

**Baseline:** Single monolithic agent prompt handling planning and execution.

**Application:** Implement two patterns: planner–executor with separate plans, and supervisor routing subtasks; measure coordination overhead, latency, and failure isolation.

**Test cases:** (1) Normal: linear subtasks. (2) Boundary: reviewer rejects one subtask. (3) Adversarial: worker agent returns plausible but unauthorized action.

**Measurement:** End-to-end latency, inter-agent messages, defect rate vs monolithic agent.

**Design question:** When does supervisor overhead exceed its fault-isolation benefit?

## Worked walkthrough

### Choose who proposes, who acts, and who checks

A support team wants two independent policy sources reviewed before proposing an answer. A planner can identify the records needed. Workers fetch them within their assigned scopes. A reviewer verifies the final claim. Each role hands off an explicit result containing the source revision and a failure reason when it cannot complete its part.

For a small workload, one worker can issue both read-only operations and compare the results. A supervisor and multiple workers add calls, coordination, and recovery states. They can help when the work is genuinely independent or needs different specialist permissions. Measure the added complexity using the actual end-to-end task.

Define an approval for the proposed effect separately from a review of the answer. A source reviewer can confirm a document without having authority to publish a notice. Test an incomplete handoff and a revised proposal that no longer matches the approval.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
patterns = {
    "monolith": {"calls": 1, "latency": 1.0},
    "planner_executor": {"calls": 3, "latency": 1.6},
    "supervisor_worker": {"calls": 5, "latency": 2.1},
}
task_risk = "high"
choice = "supervisor_worker" if task_risk == "high" else "planner_executor"
print({"pattern": choice, **patterns[choice]})
```

## Engineering practice

Compare one workflow with a supervisor and two readers for the same small task. List calls, expected handoffs, and how both approaches check the same final fact.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/08-agent-systems.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 8.4](../../labs/0804-agent-patterns.md) for the local commands and test scaffold.

## Knowledge check

1. A supervisor delegates retrieval to two workers. What should each worker return?
2. How would an independent reviewer check a critical claim?
3. Which simpler design should the supervisor pattern be compared with?

??? question "Answer guidance"
    1. A scoped result with source IDs and an explicit failure status.
    2. Consult the original authorized evidence and validate the claim against a stated rule.
    3. One workflow using parallel read-only tools and the same final verification.

## Failure clinic

**Diagnosis exercise:** How would an independent reviewer check a critical claim?

??? question "Diagnosis guidance"
    Consult the original authorized evidence and validate the claim against a stated rule.

## Evidence and further study

- Primary papers for the selected agent pattern
- Distributed-systems references for durable execution and idempotency

## Continue

[← Agent Memory and Recovery](03-agent-memory-and-recovery.md) · [Course outline](index.md#course-outline){ .study-overview } · [Multi-Agent Systems →](05-multi-agent-systems.md)
{: .study-directions .study-directions--footer }
