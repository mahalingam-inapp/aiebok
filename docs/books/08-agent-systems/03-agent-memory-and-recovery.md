# 8.3 — Agent Memory and Recovery

<p class="study-position" data-course="08-agent-systems" data-lecture="03-agent-memory-and-recovery.md">Recovery and patterns · Lecture 3 of 6</p>

[← The Agent Loop](02-the-agent-loop.md) · [Course outline](index.md#course-outline){ .study-overview } · [Agent Patterns →](04-agent-patterns.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Workflows and agent loops**

    - [Agent or Workflow?](01-agent-or-workflow.md)
    - [The Agent Loop](02-the-agent-loop.md)

    **Recovery and patterns**

    - **Agent Memory and Recovery** (current)
    - [Agent Patterns](04-agent-patterns.md)

    **Coordination and operations**

    - [Multi-Agent Systems](05-multi-agent-systems.md)
    - [Operating Long-Running Agents](06-operating-long-running-agents.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/08-agent-systems.ipynb){ download } · Use the exercise under **Lecture 03**.

## Before you begin

- Courses 05–07 or equivalent experience
- State machines
- Tools and evaluation

## Why this chapter exists

Manage working state, episodic history, durable checkpoints, resumability, compensation, and idempotent tools.

## The service is back after midnight

An approval arrived before the worker restarted. The schedule proposal and its approval must stay paired after recovery.

Persist the reviewed proposal, the decision, and the next valid transition. Exercise restart separately from replay so the team can check both continuity and duplicate prevention.

!!! note "Enduring principle"
    Continuity requires durable state and recoverable effects, not merely longer context.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Interrupted step</li><li>Load checkpoint</li><li>Check completed effects</li><li>Resume safely</li></ol>

## Core concepts

### Checkpoints

Checkpoints persist durable agent state so interrupted runs resume without repeating side effects. See the [Checkpoints concept card](../../concepts/cards/checkpoints.md).

**Example:** After approval gate, checkpoint stores pending payment until human approves, then continues.

**Evidence of understanding:** Kill run mid-loop, restore checkpoint, verify idempotent tools are not duplicated.

### Episodic Memory

Episodic memory stores past run trajectories—what was tried, what failed—for future reference within or across sessions. See the [Episodic Memory concept card](../../concepts/cards/episodic-memory.md).

**Example:** Remembering last week's failed migration path prevents repeating the same broken sequence.

**Evidence of understanding:** Retrieve relevant episodes for similar goals and measure retry avoidance rate.

### Recovery

Recovery restores consistent state after crashes, tool failures, or partial commits. It requires durable checkpoints and compensating actions. See the [Recovery concept card](../../concepts/cards/recovery.md).

**Example:** After payment timeout, recovery verifies ledger state before retry or refund.

**Evidence of understanding:** Inject crash at each step and verify recovery reaches consistent terminal state.

### Compensation

Compensation undo or offsets partial effects when later steps fail—Saga pattern for agents. Without it, retries duplicate charges or records. See the [Compensation concept card](../../concepts/cards/compensation.md).

**Example:** Failed booking after charge triggers automatic refund compensation transaction.

**Evidence of understanding:** Simulate mid-saga failure and verify compensation returns system to pre-transaction state.

### Idempotency

Idempotent tools produce the same effect when called repeatedly with the same idempotency key. Agents retry safely only when tools support this. See the [Idempotency concept card](../../concepts/cards/idempotency.md).

**Example:** create_ticket with idempotency key 'abc' must not spawn duplicate tickets on retry.

**Evidence of understanding:** Call the same tool twice with identical keys and verify single side effect.

## Worked example

**Situation:** A worker records that a laptop has been assigned, then stops before saving the completed checkpoint.

**Baseline:** On restart, repeat every action whose checkpoint says incomplete.

**Application:** Save a stable request ID before acting. On restart, query the destination under that ID and reuse the result rather than writing a second record.

**Test cases:** First execution, restart after the destination write, and replay after completion.

**Measurement:** Count destination records and validate the returned result. In this single-worker fixture all replays use one record.

**Design question:** What guarantee would the destination need if two workers could resume concurrently?

## Worked walkthrough

### Recover the effect recorded before a checkpoint

A laptop assignment is written under req-1. The worker stops before changing its local checkpoint to complete. On restart, the incomplete checkpoint says what the worker intended, while the destination shows what actually happened. Read both before attempting another write.

The demonstration persists the request ID in one local file and the result in another. Reloading the files and replaying the ID returns the old assignment. The result count remains one. This fixture assumes a single worker and no crash during a file write. For two workers, a durable uniqueness constraint or an idempotent destination is needed to prevent concurrent duplicate effects.

If the effect cannot be confirmed and the destination cannot deduplicate, send the case to an operator. Compensation is a new action, such as canceling a reservation. It needs its own identity, authorization, and possible failure handling. Drawing the timeline of requested, applied, and recorded states makes these cases much easier to evaluate.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
from pathlib import Path
from tempfile import TemporaryDirectory
import json

def apply_once(destination, request_id, value):
    if destination.exists():
        results = json.loads(destination.read_text())
    else:
        results = {}
    if request_id not in results:
        results[request_id] = value
        destination.write_text(json.dumps(results))
    return results[request_id]

with TemporaryDirectory() as folder:
    output = Path(folder) / "orders.json"
    checkpoint = Path(folder) / "checkpoint.json"
    checkpoint.write_text(json.dumps({"request_id": "req-1", "done": False}))
    apply_once(output, "req-1", "laptop assigned")
    # Simulate interruption before the checkpoint is marked done.
    restored = json.loads(checkpoint.read_text())
    assert not restored["done"]
    result = apply_once(output, restored["request_id"], "laptop assigned")
    assert len(json.loads(output.read_text())) == 1
    print("Restored result:", result)
# The file fixture assumes one worker and no interruption during a file write.
```

## Engineering practice

Copy the example checkpoint and simulate a crash after a successful write. Replay using a stable request key and record how many destination records exist.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/08-agent-systems.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 8.3](../../labs/0803-agent-memory-and-recovery.md) for the local commands and test scaffold.

## Knowledge check

1. A job crashes after a request was sent. Does an unmarked checkpoint prove the request had no effect?
2. How can the worker resume without issuing a second effect?
3. When might an explicit compensating action be needed?

??? question "Answer guidance"
    1. No. The destination may already have completed it.
    2. Query the destination or reuse a durable idempotency key.
    3. When a completed step must be reversed after a later failure and reversal is safe and authorized.

## Failure clinic

**Diagnosis exercise:** How can the worker resume without issuing a second effect?

??? question "Diagnosis guidance"
    Query the destination or reuse a durable idempotency key.

## Evidence and further study

- Primary papers for the selected agent pattern
- Distributed-systems references for durable execution and idempotency

## Continue

[← The Agent Loop](02-the-agent-loop.md) · [Course outline](index.md#course-outline){ .study-overview } · [Agent Patterns →](04-agent-patterns.md)
{: .study-directions .study-directions--footer }
