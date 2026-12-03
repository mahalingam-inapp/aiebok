# Turn acceptance cases into an agent implementation brief

<p class="study-position" data-course="coding-agent-delivery" data-lecture="01-turn-acceptance-cases-into-an-agent-implementation-brief.md">Specify and review a bounded change · Lecture 1 of 4</p>

[Course outline](index.md#course-outline){ .study-overview } · [Use instructions, skills, and scoped tools →](02-use-instructions-skills-and-scoped-tools.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Specify and review a bounded change**

    - **Turn acceptance cases into an agent implementation brief** (current)
    - [Use instructions, skills, and scoped tools](02-use-instructions-skills-and-scoped-tools.md)

    **Coordinate work and verify delivery**

    - [Delegate independent reviews and integrate one tested change](03-delegate-independent-reviews-and-integrate-one-tested-change.md)
    - [Compare traces, regression evidence, and rollback](04-compare-traces-regression-evidence-and-rollback.md)

## What you will learn

Give an agent a narrow change with observable expected behavior and permitted scope.

## Freeze the counterexample

The current function drafts everything, including urgent access requests.

Write down both the failure to fix and a routine case to preserve. Keep the baseline output beside the patched run.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Reported behavior</li><li>Freeze acceptance cases</li><li>Write a bounded change brief</li></ol>

## How it works

Name the files, public interface, stable behavior, and a case that exposes the gap. Keep the expected outputs separate from the proposed patch. Run the baseline first and retain its output so the reviewer can distinguish a newly fixed failure from an existing one.

### Describe what must stay true

An agent needs enough context to reproduce a problem and review its own change. Point it to the contract, the allowed file scope, and a known failure. Ask it to preserve a passing case, report the exact check, and leave a small diff. A rejected event and a corrected event with the same ID protect a stronger invariant than a test that only asks whether a routine request succeeds.

### Show the coding agent a failing case with a stable result

Use a routine fare request as the control. It should still enter the draft queue after the change. An urgent access request currently enters the draft queue and should instead need review. Record the input and expected disposition for both before requesting a patch.

In a brief, identify the local routing function and permitted files. Require the original results beside the new ones. Save the implementation choice for the patch proposal. A reviewer can judge whether the change meets the requirement by replaying those same cases and looking for unintended changes.

## Worked example

The baseline assumes every request goes into the draft queue. An urgent access request should go to review. That difference is a reproducible counterexample.

### Follow the example

**Given:** Routine is expected to draft and urgent is expected to wait for review. The baseline drafts both.

**Walkthrough:** Write the urgent case as the change and preserve routine as a regression check.

## Follow the code

Run this cell in Python 3.10 or later. Read the inputs and checks before running it. Use the practice below to change one assumption and compare the result.

```python
cases = (
    ("routine", {"id": "HL-101", "category": "fare", "urgency": "routine"}, "draft"),
    ("urgent", {"id": "HL-102", "category": "access", "urgency": "urgent"}, "review"),
    ("malformed", {"id": "HL-103", "category": "billing", "urgency": "routine"}, "reject"),
    ("corrected", {"id": "HL-103", "category": "access", "urgency": "routine"}, "draft"),
    ("replay", {"id": "HL-101", "category": "fare", "urgency": "routine"}, "duplicate"),
)


def baseline(event):
    return "draft"


assert baseline(cases[0][1]) == cases[0][2]
assert baseline(cases[1][1]) != cases[1][2]
print("baseline differences", [name for name, event, expected in cases if baseline(event) != expected])
```

## Try it yourself

Run the baseline against the cases. Write a short brief that preserves routine routing and adds urgent review.

[Download the workbook](../../assets/notebooks/coding-agent-delivery.ipynb){ download } and run through **Lecture 01** in order. See [Jupyter setup](../../labs/notebooks/index.md#set-up-jupyter) if needed.

??? success "Compare your answer"
    The routine case passes and the urgent case fails in the baseline. The brief should name both without specifying the implementation.

## Continue

[Course outline](index.md#course-outline){ .study-overview } · [Use instructions, skills, and scoped tools →](02-use-instructions-skills-and-scoped-tools.md)
{: .study-directions .study-directions--footer }
