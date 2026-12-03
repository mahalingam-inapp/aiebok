# Compare traces, regression evidence, and rollback

<p class="study-position" data-course="coding-agent-delivery" data-lecture="04-compare-traces-regression-evidence-and-rollback.md">Coordinate work and verify delivery · Lecture 4 of 4</p>

[← Delegate independent reviews and integrate one tested change](03-delegate-independent-reviews-and-integrate-one-tested-change.md) · [Course outline](index.md#course-outline){ .study-overview } · [Course project →](index.md#course-project)
{: .study-directions }

??? note "Jump to a lecture"

    **Specify and review a bounded change**

    - [Turn acceptance cases into an agent implementation brief](01-turn-acceptance-cases-into-an-agent-implementation-brief.md)
    - [Use instructions, skills, and scoped tools](02-use-instructions-skills-and-scoped-tools.md)

    **Coordinate work and verify delivery**

    - [Delegate independent reviews and integrate one tested change](03-delegate-independent-reviews-and-integrate-one-tested-change.md)
    - **Compare traces, regression evidence, and rollback** (current)

## What you will learn

Produce a release record tied to a fixed revision, a test report, and an operator decision.

## Review the revision that actually ran

A report says the candidate is ready but omits the fixture about a replay.

Hold the change until every expected case is present. Tie the report to the exact revision and record the next owner.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Candidate and frozen results</li><li>Verify each disposition</li><li>Hold or approve that revision</li></ol>

## How it works

Compare the same frozen cases across candidate implementations. Keep request-level outcomes and summarize critical failures separately. Bind review to the actual revision and route real publishing through the normal release process. The operator should know which stable build or workflow definition to restore.

### Treat a missing result as a release failure

A release record needs the same IDs and expected dispositions as the original contract. A summary that says five runs succeeded is weaker than the five actual outputs. Ask who approved the specific revision and what they ran. Keep a previous definition or commit and a manual route the next operator can reach. The notebook uses exact comparisons to show why dropping one result or accepting a second draft must block release.

### Write the handoff at the first changed disposition

The fixture expects draft, review, reject, draft, and duplicate in order. If the fifth outcome becomes draft, both an expected duplicate is missing and an extra draft was allowed. That record blocks the revision even if the first four outcomes are correct.

Capture the expected and actual outcome, the input identifier, the reviewed revision, and the next owner. The local test can report an eligible revision, while a real release also needs an approved environment, connectors, and rollback owner. Re-run the accepted cases against the actual revision selected for release.

## Worked example

The candidate matches all four outcomes. A deliberately wrong implementation leaks a duplicate into the draft queue and fails the critical release check.

### Follow the example

**Given:** A candidate reports the first four of five results correctly.

**Walkthrough:** Hold the reviewed revision until the missing replay result is available. A partial report leaves duplication untested.

## Follow the code

[Download the workbook](../../assets/notebooks/coding-agent-delivery.ipynb){ download } and run the earlier cells before this one. Read the inputs and checks before running it. Use the practice below to change one assumption and compare the result.

```python
def review(revision, results):
    failures = [name for (name, _, expected), actual in zip(cases, results, strict=False)
                if actual != expected]
    complete = len(cases) == len(results)
    return {"revision": revision, "eligible": complete and not failures,
            "failures": failures, "complete": complete}


assert review("reviewed-r1", observed)["eligible"]
assert not review("reviewed-r1", observed[:-1])["eligible"]
assert review("candidate-r2", [*observed[:-1], "draft"])["failures"] == ["replay"]
print(review("reviewed-r1", observed))
```

## Try it yourself

Run the gate with and without the duplicate result. Write the reviewer handoff using the observed outcome.

[Download the workbook](../../assets/notebooks/coding-agent-delivery.ipynb){ download } and run through **Lecture 04** in order. See [Jupyter setup](../../labs/notebooks/index.md#set-up-jupyter) if needed.

??? success "Compare your answer"
    Hold on any missing or unexpected disposition. Record the exact candidate revision, first failure, and the next accountable owner.

## Continue

[← Delegate independent reviews and integrate one tested change](03-delegate-independent-reviews-and-integrate-one-tested-change.md) · [Course outline](index.md#course-outline){ .study-overview } · [Course project →](index.md#course-project)
{: .study-directions .study-directions--footer }
