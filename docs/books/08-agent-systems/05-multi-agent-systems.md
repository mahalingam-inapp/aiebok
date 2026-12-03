# 8.5 — Multi-Agent Systems

<p class="study-position" data-course="08-agent-systems" data-lecture="05-multi-agent-systems.md">Coordination and operations · Lecture 5 of 6</p>

[← Agent Patterns](04-agent-patterns.md) · [Course outline](index.md#course-outline){ .study-overview } · [Operating Long-Running Agents →](06-operating-long-running-agents.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Workflows and agent loops**

    - [Agent or Workflow?](01-agent-or-workflow.md)
    - [The Agent Loop](02-the-agent-loop.md)

    **Recovery and patterns**

    - [Agent Memory and Recovery](03-agent-memory-and-recovery.md)
    - [Agent Patterns](04-agent-patterns.md)

    **Coordination and operations**

    - **Multi-Agent Systems** (current)
    - [Operating Long-Running Agents](06-operating-long-running-agents.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/08-agent-systems.ipynb){ download } · Use the exercise under **Lecture 05**.

## Before you begin

- Courses 05–07 or equivalent experience
- State machines
- Tools and evaluation

## Why this chapter exists

Study delegation, role boundaries, communication, shared state, consensus, conflict, security, and why many tasks do not need multiple agents.

## Two specialists disagree

One agent optimizes staffing and another minimizes changes to volunteers’ schedules. Both proposals pass their own tests.

Define a shared outcome and an explicit conflict-resolution rule. Let a reviewer see the trade-off instead of adding more agents. Track who made the final decision and which constraints they accepted.

!!! note "Enduring principle"
    More agents increase organizational complexity faster than raw capability.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Shared objective</li><li>Delegate scoped tasks</li><li>Reconcile evidence</li><li>Commit through one owner</li></ol>

## Core concepts

### Delegation

Delegation assigns subtasks to specialized agents or tools with scoped permissions. Poor delegation boundaries cause duplicated work or authority gaps. See the [Delegation concept card](../../concepts/cards/delegation.md).

**Example:** Legal sub-agent handles contract clauses; main agent cannot invoke legal tools directly.

**Evidence of understanding:** Audit delegation graph for cycles and privilege escalation paths.

### Coordination

Coordination synchronizes multiple agents—shared queues, locks, message passing—to avoid conflicting actions. It adds latency and failure modes. See the [Coordination concept card](../../concepts/cards/coordination.md).

**Example:** Two workers must not edit the same document; lease coordinates exclusive access.

**Evidence of understanding:** Stress test concurrent agents and measure conflict rate with and without coordination.

### Shared State

Shared state stores variables visible to multiple agents—task boards, evidence pools. Consistency requires versioning or transactional updates. See the [Shared State concept card](../../concepts/cards/shared-state.md).

**Example:** Research evidence store accumulates URLs all workers cite; stale entries need TTL.

**Evidence of understanding:** Verify concurrent writes do not lose updates using version counters or locks.

### Consensus

Consensus protocols align multiple agents on a decision before action—voting, debate, or judge model. Useful when single-agent judgment is unreliable. See the [Consensus concept card](../../concepts/cards/consensus.md).

**Example:** Three agents vote on classification before automated ticket routing proceeds.

**Evidence of understanding:** Compare accuracy of consensus versus single agent on ambiguous case set.

### Role Isolation

Role isolation restricts each agent to tools and data matching its role, limiting blast radius of compromise or error. See the [Role Isolation concept card](../../concepts/cards/role-isolation.md).

**Example:** Billing agent cannot access HR records even if prompt requests it.

**Evidence of understanding:** Attempt cross-role tool access in tests and expect hard denial.

## Worked example

**Situation:** Engineering proposes five specialized agents for onboarding; operations struggles with coordination failures.

**Baseline:** Five agents with shared scratchpad and no role isolation—conflicting writes.

**Application:** Split research-only subtask across workers with role boundaries, shared read-only evidence store, supervisor merge; compare to single agent with parallel tool calls.

**Test cases:** (1) Normal: parallel document fetches. (2) Boundary: two workers propose conflicting access levels. (3) Adversarial: compromised worker poisons shared state.

**Measurement:** Conflict incidents, total tokens, task success vs single-agent parallel tools.

**Design question:** When do parallel tools inside one agent suffice instead of multiple agents?

## Worked walkthrough

### Resolve conflicting evidence before merging results

Two workers report 240 and 300 for the same leave-v2 cap. Averaging yields 270, which neither worker found. Store each extracted claim with its field, source revision, and evidence location. Keep the conflicting results visible and ask for the controlling source or human review before applying any effect.

A report of 500 for another document's expense cap is a different claim. The demonstration groups values by source and field so those unrelated numbers do not conflict. Real claims may also need region, audience, or effective date. Define the identity of the claim before defining agreement.

Delegation creates useful parallelism only when responsibilities and information boundaries are clear. Test a late worker and a conflicting worker, not just unanimous clean results. Compare against one workflow making parallel reads to see whether separate agent roles solve a problem that simpler concurrency cannot.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
def reconcile(reports):
    values = {}
    for source, field, value in reports:
        values.setdefault((source, field), set()).add(value)
    return {key: sorted(options) for key, options in values.items() if len(options) > 1}

reports = [("leave-v2", "cap", 240), ("expenses-v1", "cap", 500)]
assert not reconcile(reports)
reports.append(("leave-v2", "cap", 300))
assert reconcile(reports) == {("leave-v2", "cap"): [240, 300]}
print("conflicts requiring review", reconcile(reports))
```

**Read the result.** Reports on different source fields can disagree numerically without a conflict. The fixture flags only distinct values for the same source and field.

## Engineering practice

Replay the two conflicting policy caps. Add the version and source of each value, and return a review result when there is no controlling source.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/08-agent-systems.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 8.5](../../labs/0805-multi-agent-systems.md) for the local commands and test scaffold.

## Knowledge check

1. Two workers report 240 and 300 for one policy cap. Should the aggregator average them?
2. What information makes the disagreement resolvable?
3. What should the system do while the conflict is unresolved?

??? question "Answer guidance"
    1. No. The numbers are competing factual claims.
    2. Record the source version, extracted passage, and worker identity for each.
    3. Withhold the action and send the evidence to review.

## Failure clinic

**Diagnosis exercise:** What information makes the disagreement resolvable?

??? question "Diagnosis guidance"
    Record the source version, extracted passage, and worker identity for each.

## Evidence and further study

- Primary papers for the selected agent pattern
- Distributed-systems references for durable execution and idempotency

## Continue

[← Agent Patterns](04-agent-patterns.md) · [Course outline](index.md#course-outline){ .study-overview } · [Operating Long-Running Agents →](06-operating-long-running-agents.md)
{: .study-directions .study-directions--footer }
