# 8.6 — Operating Long-Running Agents

<p class="study-position" data-course="08-agent-systems" data-lecture="06-operating-long-running-agents.md">Coordination and operations · Lecture 6 of 6</p>

[← Multi-Agent Systems](05-multi-agent-systems.md) · [Course outline](index.md#course-outline){ .study-overview } · [Course project →](index.md#course-project)
{: .study-directions }

??? note "Jump to a lecture"

    **Workflows and agent loops**

    - [Agent or Workflow?](01-agent-or-workflow.md)
    - [The Agent Loop](02-the-agent-loop.md)

    **Recovery and patterns**

    - [Agent Memory and Recovery](03-agent-memory-and-recovery.md)
    - [Agent Patterns](04-agent-patterns.md)

    **Coordination and operations**

    - [Multi-Agent Systems](05-multi-agent-systems.md)
    - **Operating Long-Running Agents** (current)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/08-agent-systems.ipynb){ download } · Use the exercise under **Lecture 06**.

## Before you begin

- Courses 05–07 or equivalent experience
- State machines
- Tools and evaluation

## Why this chapter exists

Design durable orchestration, queues, scheduling, leases, approvals, monitoring, incident response, and safe cancellation.

## Late results are still real results

A calendar operation times out and returns success after the worker is ready to retry. Volunteers are already seeing a new shift.

Use a stable operation identifier and inspect the external result before retrying an uncertain effect. Record whether it was completed, pending, or requires reconciliation so the operator knows what to do after restart.

!!! note "Enduring principle"
    Long-running agents are distributed systems with probabilistic decision components.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Long-running task</li><li>Persist progress</li><li>Enforce limits and retries</li><li>Escalate the exception</li></ol>

## Core concepts

### Durable Execution

Durable execution persists workflow state across process restarts and deploys—Temporal, Step Functions patterns. Long agents need this, not in-memory loops alone. See the [Durable Execution concept card](../../concepts/cards/durable-execution.md).

**Example:** Day-long onboarding workflow survives server restart and resumes at last checkpoint.

**Evidence of understanding:** Kill worker mid-run twice and verify exactly-once side effects for non-idempotent steps.

### Queues

Queues decouple agent work submission from processing, smoothing load and enabling retries. Poison messages need dead-letter handling. See the [Queues concept card](../../concepts/cards/queues.md).

**Example:** Approval tasks queue while humans respond; workers poll with backoff.

**Evidence of understanding:** Measure queue depth p95 and time-to-drain under 2× normal submit rate.

### Leases

Leases grant temporary exclusive ownership of a resource—document, ticket, shard—preventing duplicate processing. Expired leases must reclaim safely. See the [Leases concept card](../../concepts/cards/leases.md).

**Example:** Worker holds 60s lease on ticket; another worker picks up only after lease expiry.

**Evidence of understanding:** Simulate worker death before lease expiry and verify safe reassignment.

### Human Oversight

Human oversight defines when and how people supervise agents—monitoring dashboards, escalation queues, kill switches. It scales only with clear triggers. See the [Human Oversight concept card](../../concepts/cards/human-oversight.md).

**Example:** Escalate to human when confidence < 0.7 or spend > $1 on a single task.

**Evidence of understanding:** Track escalation rate, human resolution time, and override frequency weekly.

### Cancellation

Cancellation stops in-flight agent work cleanly—revoke leases, abort tool calls, compensate partial effects. Users need cancel when plans change. See the [Cancellation concept card](../../concepts/cards/cancellation.md).

**Example:** User cancels long research job; system stops tools and marks run cancelled, not failed.

**Evidence of understanding:** Cancel at random steps and verify no orphaned side effects remain.

## Worked example

**Situation:** Onboarding agent runs up to 24 hours with human approvals; SRE needs SLOs and safe cancellation.

**Baseline:** Fire-and-forget background job with no lease or monitoring.

**Application:** Design durable orchestration with queue, worker leases, approval webhooks, heartbeat monitoring, cancel propagates to in-flight tools, runbook for stuck runs.

**Test cases:** (1) Normal: completes within SLO. (2) Boundary: approval waits 12 hours. (3) Adversarial: worker crash mid-lease without release.

**Measurement:** SLO adherence, stuck-run detection time, clean cancel success rate.

**Design question:** What lease duration balances slow approvals against fast failure detection?

## Worked walkthrough

### Draw the timeline for an expired lease

Worker A receives a lease and starts a job. Its lease expires while a destination call is in flight. Worker B can acquire a new lease and continue, while A could still finish. A lease limits which worker should act. Once a timeout has happened, the destination still needs idempotency or a way to reject a stale worker's write.

Write down invoked, applied, recorded, and acknowledged events. Simulate interruption after applied and before recorded. On replay a well-designed destination returns the prior result under the same key. The queue should not acknowledge completion until the result or its recoverable reference is durable.

Human pauses and cancellation belong in the same state model. A cancellation request can stop future actions while leaving prior work visible. Record separate terminal outcomes and include the last verified step, outstanding effects, and accountable owner in the handoff.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
SLO_HOURS = 24
lease_minutes = 30
elapsed = 12 * 60
renewals = elapsed // lease_minutes
print({"elapsed_min": elapsed, "lease_renewals": renewals, "within_slo": elapsed <= SLO_HOURS * 60})
```

## Engineering practice

Draw the lease timeline for two simulated workers. Identify when takeover is allowed and demonstrate how the destination prevents a duplicate write.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/08-agent-systems.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 8.6](../../labs/0806-operating-long-running-agents.md) for the local commands and test scaffold.

## Knowledge check

1. A worker's lease expires while a request is still in flight. May a new worker take over?
2. Why can takeover still produce two writes?
3. How do you test recovery?

??? question "Answer guidance"
    1. Yes, once the queue grants a new lease.
    2. The original worker may still finish. The destination needs idempotency or must reject stale workers.
    3. Interrupt a worker just after a simulated effect, then resume and confirm a single stored result.

## Failure clinic

**Diagnosis exercise:** Why can takeover still produce two writes?

??? question "Diagnosis guidance"
    The original worker may still finish. The destination needs idempotency or must reject stale workers.

## Evidence and further study

- Primary papers for the selected agent pattern
- Distributed-systems references for durable execution and idempotency

## Continue

[← Multi-Agent Systems](05-multi-agent-systems.md) · [Course outline](index.md#course-outline){ .study-overview } · [Course project →](index.md#course-project)
{: .study-directions .study-directions--footer }
