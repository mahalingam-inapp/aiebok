# Agent Systems

Technical course 08 · 3 sections · 6 lectures · 10–12 hours of lecture and practice time, plus the project

Design agentic systems as bounded stateful architectures rather than treating autonomy as a model feature.

[Start the first lecture](01-agent-or-workflow.md){ .md-button .md-button--primary .study-start data-course="08-agent-systems" }
[Download the course notebook](../../assets/notebooks/08-agent-systems.ipynb){ .md-button download }

## Practice case · Tuesday's volunteer calendar

Lena coordinates a volunteer program. Choosing a candidate schedule can be flexible, but publishing repeated or unapproved calendar changes wastes other people’s time. She needs the workflow to survive overnight outages with a comprehensible activity history.

This fictional case continues through the lectures.

For a documented comparison, read [Why GitHub paused queued work](../../casebook/paused-jobs.md).

## Entry prerequisites

- Courses 05–07 or equivalent experience
- State machines
- Tools and evaluation

## Course outline

### Workflows and agent loops

- [01 · Agent or Workflow?](01-agent-or-workflow.md){ .study-lecture data-lecture="01-agent-or-workflow.md" }
- [02 · The Agent Loop](02-the-agent-loop.md){ .study-lecture data-lecture="02-the-agent-loop.md" }

**Checkpoint**

Identify where a fixed workflow is sufficient. Write an invariant for a bounded loop.

??? success "Compare your answer"
    Use the fixed path if the sequence is known. One invariant is that each iteration either advances a verified step or consumes a finite attempt.

### Recovery and patterns

- [03 · Agent Memory and Recovery](03-agent-memory-and-recovery.md){ .study-lecture data-lecture="03-agent-memory-and-recovery.md" }
- [04 · Agent Patterns](04-agent-patterns.md){ .study-lecture data-lecture="04-agent-patterns.md" }

**Checkpoint**

Record what must survive a restart so an approved action is handled once.

??? success "Compare your answer"
    Persist the action and revision approved, its step status, and a stable idempotency key. Test a restart after the effect but before checkpointing.

### Coordination and operations

- [05 · Multi-Agent Systems](05-multi-agent-systems.md){ .study-lecture data-lecture="05-multi-agent-systems.md" }
- [06 · Operating Long-Running Agents](06-operating-long-running-agents.md){ .study-lecture data-lecture="06-operating-long-running-agents.md" }

**Checkpoint**

Choose a stopping rule and specify what evidence an operator receives on failure.

??? success "Compare your answer"
    Separate goal reached from attempt budget spent. Give the operator the last persisted step, outcome, request ID, and safe resume or manual route.

## Notebook workshop

Trace the example from planning to its approval pause, then resume after approval and verify that it reaches completion.

The state machine pauses at approval, resumes after approval, and terminates within the attempt budget. The notebook includes the workshop and its checks. [Course code sample](../../code-samples/08-agent-state-machine.py) · [Notebook setup](../../labs/notebooks/index.md)

<span id="book-project"></span>

## Course project

### Start here

Start with the local onboarding workflow. Use a successful request, a request awaiting approval, and a simulated interruption after a write. [Download the course notebook](../../assets/notebooks/08-agent-systems.ipynb){ download }.

### What to submit

Submit a state table and a runnable or simulated replay showing persisted state, the approval decision, and the destination's record count.

### How to check your work

The paused request does not write. Restart after the simulated interruption and demonstrate one final record and a traceable termination reason.

## Suggested three-week schedule

- **Week 1:** Complete the first section and its checkpoint.
- **Week 2:** Complete the second section and start the project.
- **Week 3:** Complete the final section and the notebook workshop. Evaluate and review the project.

## Self-review

- Compare your lecture and section answers with the supplied guidance.
- Run the notebook workshop and save the output for the original and changed case.
- Use the course project's checks to review your submission. Include a case where your approach fails or needs a handoff.

## Anchor readings

- Primary papers for the selected agent pattern
- Distributed-systems references for durable execution and idempotency

[All courses](../../courses/index.md) · [Learning paths](../../getting-started/learning-paths/index.md)
