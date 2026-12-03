# Use instructions, skills, and scoped tools

<p class="study-position" data-course="coding-agent-delivery" data-lecture="02-use-instructions-skills-and-scoped-tools.md">Specify and review a bounded change · Lecture 2 of 4</p>

[← Turn acceptance cases into an agent implementation brief](01-turn-acceptance-cases-into-an-agent-implementation-brief.md) · [Course outline](index.md#course-outline){ .study-overview } · [Delegate independent reviews and integrate one tested change →](03-delegate-independent-reviews-and-integrate-one-tested-change.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Specify and review a bounded change**

    - [Turn acceptance cases into an agent implementation brief](01-turn-acceptance-cases-into-an-agent-implementation-brief.md)
    - **Use instructions, skills, and scoped tools** (current)

    **Coordinate work and verify delivery**

    - [Delegate independent reviews and integrate one tested change](03-delegate-independent-reviews-and-integrate-one-tested-change.md)
    - [Compare traces, regression evidence, and rollback](04-compare-traces-regression-evidence-and-rollback.md)

## What you will learn

Separate durable repository instructions, reusable checks, and per-task permissions.

## Make the skill a reproducible check

A teammate's prompt asks for a fix and says only ‘make sure it works.’

Name the local verifier and its expected outputs in a short skill. Use the same mechanism regardless of the editor or model.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Repository rules and skill</li><li>Validate the fixture locally</li><li>Report exact results</li></ol>

## How it works

Repository instructions define working boundaries. A skill packages a repeatable procedure with a trigger and expected output. Tool capabilities and runtime permissions determine what an agent can actually read or change. Explicitly keep publishing and real connectors outside the local implementation exercise.

### Keep durable instructions and task instructions separate

Use the repository's supported rule mechanism to record boundaries and build commands. Put a repeatable acceptance procedure in a short verification skill, then ask the agent to use it for this change. Codex, Cursor, OpenCode, and Claude Code organize these files differently. The procedure can remain the same. Actual permissive tool settings may extend beyond a prompt, so restrict available tools and use a sandbox for the exercise.

### Decide what belongs in a rule, a skill, and a permission

A standing rule might say to retain existing public dispositions. A verification skill can say to run the intake fixture and compare the results for a routine record, an urgent record, and a malformed one. Runtime permissions decide whether the assistant may edit the local module or reach a network destination.

For the malformed trial, use a category supplied as a list. The patched code returns reject rather than guessing a category. Record the result beside a valid request. When verifying the same change in another editor, reuse the acceptance cases and report the exact patch or revision you evaluated.

## Worked example

A patch routes allowed categories and validates urgency. A verification skill runs the same contract regardless of which coding agent wrote the function.

### Follow the example

**Given:** The fixture accepts fare as a string. A candidate receives the list ['fare'].

**Walkthrough:** Reject the invalid field. Running the same fixture across tools makes this check reproducible.

## Follow the code

[Download the workbook](../../assets/notebooks/coding-agent-delivery.ipynb){ download } and run the earlier cells before this one. Read the inputs and checks before running it. Use the practice below to change one assumption and compare the result.

```python
def route(event):
    identifier = event.get("id")
    if (not isinstance(identifier, str) or not identifier or identifier.strip() != identifier
            or event.get("category") not in ("fare", "access")
            or event.get("urgency") not in ("routine", "urgent")):
        return "reject"
    return "review" if event["urgency"] == "urgent" else "draft"


assert route(cases[0][1]) == "draft"
assert route(cases[1][1]) == "review"
assert route({**cases[0][1], "category": ["fare"]}) == "reject"
print("route checks passed")
```

## Try it yourself

Run the implementation on the original cases and try a non-string category or an unrecognized urgency value.

[Download the workbook](../../assets/notebooks/coding-agent-delivery.ipynb){ download } and run through **Lecture 02** in order. See [Jupyter setup](../../labs/notebooks/index.md#set-up-jupyter) if needed.

??? success "Compare your answer"
    Routine and urgent cases go to the expected queues. The malformed request is rejected before its value reaches routing.

## Continue

[← Turn acceptance cases into an agent implementation brief](01-turn-acceptance-cases-into-an-agent-implementation-brief.md) · [Course outline](index.md#course-outline){ .study-overview } · [Delegate independent reviews and integrate one tested change →](03-delegate-independent-reviews-and-integrate-one-tested-change.md)
{: .study-directions .study-directions--footer }
