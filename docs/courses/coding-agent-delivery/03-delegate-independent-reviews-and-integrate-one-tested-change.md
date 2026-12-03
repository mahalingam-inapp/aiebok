# Delegate independent reviews and integrate one tested change

<p class="study-position" data-course="coding-agent-delivery" data-lecture="03-delegate-independent-reviews-and-integrate-one-tested-change.md">Coordinate work and verify delivery · Lecture 3 of 4</p>

[← Use instructions, skills, and scoped tools](02-use-instructions-skills-and-scoped-tools.md) · [Course outline](index.md#course-outline){ .study-overview } · [Compare traces, regression evidence, and rollback →](04-compare-traces-regression-evidence-and-rollback.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Specify and review a bounded change**

    - [Turn acceptance cases into an agent implementation brief](01-turn-acceptance-cases-into-an-agent-implementation-brief.md)
    - [Use instructions, skills, and scoped tools](02-use-instructions-skills-and-scoped-tools.md)

    **Coordinate work and verify delivery**

    - **Delegate independent reviews and integrate one tested change** (current)
    - [Compare traces, regression evidence, and rollback](04-compare-traces-regression-evidence-and-rollback.md)

## What you will learn

Use read-only review roles or separate worktrees with a common acceptance contract.

## Have the reviewers ask different questions

One reviewer checks type validation. Another checks repeated IDs and late corrections.

Collect the smallest reproductions. Integrate one compatible change after both reviewers finish.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Candidate revision</li><li>Review malformed and replay cases independently</li><li>Integrate one change</li></ol>

## How it works

Give reviewers independent questions and the same revision. Ask for reproducible evidence, not alternative copies of the patch. The integrator resolves disagreements and validates a common change. When multiple writers are needed, isolate their work and coordinate the files and interfaces first.

### Assign different evidence to different reviewers

Independent reviewers can read the same baseline and candidate without touching the patch. Give one the scope and validation check and another the duplicate behavior. Require both to report a concrete case and where it fails. An integrator owns the change. If two agents must write, split files or use separate worktrees and agree on the interface before comparing overlapping results.

### Review two independent conditions on one revision

Ask one reviewer whether validation rejects a malformed event without consuming its ID. Ask a second to replay the same valid event and check that the duplicate does not create a second draft. Both use the same local fixture and reviewed revision. They return observations the integrator can reproduce.

The sequence matters: validate first, reserve an ID for a valid event, then return the stored result for that ID on replay. A set kept in memory demonstrates these batch outcomes. Across multiple workers or restarts, replay safety depends on the destination or a durable uniqueness contract.

## Worked example

One reviewer looks for invalid input handling. Another replays a request ID with a changed payload. The integrator adds replay protection and records both checks.

### Follow the example

**Given:** One reviewer sees the rejected billing event and another sees the valid request repeated.

**Walkthrough:** Check that rejecting billing does not consume its ID and that the valid replay does not create a second draft.

## Follow the code

[Download the workbook](../../assets/notebooks/coding-agent-delivery.ipynb){ download } and run the earlier cells before this one. Read the inputs and checks before running it. Use the practice below to change one assumption and compare the result.

```python
def run_batch(events):
    seen = set()
    dispositions = []
    for event in events:
        result = route(event)
        if result != "reject":
            identifier = event["id"]
            if identifier in seen:
                result = "duplicate"
            else:
                seen.add(identifier)
        dispositions.append(result)
    return dispositions


observed = run_batch([event for _, event, _ in cases])
assert observed[-1] == "duplicate"
assert observed[2:4] == ["reject", "draft"]
print(observed)
```

## Try it yourself

Replay a valid request twice, then repeat a malformed request with the same ID. Explain when an ID should be recorded.

[Download the workbook](../../assets/notebooks/coding-agent-delivery.ipynb){ download } and run through **Lecture 03** in order. See [Jupyter setup](../../labs/notebooks/index.md#set-up-jupyter) if needed.

??? success "Compare your answer"
    In this batch design, a valid request reserves its ID. Malformed events fail first so they cannot consume an ID. Persistent destinations need an atomic reservation or idempotent write.

## Continue

[← Use instructions, skills, and scoped tools](02-use-instructions-skills-and-scoped-tools.md) · [Course outline](index.md#course-outline){ .study-overview } · [Compare traces, regression evidence, and rollback →](04-compare-traces-regression-evidence-and-rollback.md)
{: .study-directions .study-directions--footer }
