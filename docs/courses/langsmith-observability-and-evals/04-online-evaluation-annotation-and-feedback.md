# Online evaluation, annotation, and feedback

<p class="study-position" data-course="langsmith-observability-and-evals" data-lecture="04-online-evaluation-annotation-and-feedback.md">Evaluate and act on feedback · Lecture 4 of 4</p>

[← Offline experiments and release decisions](03-offline-experiments-and-release-decisions.md) · [Course outline](index.md#course-outline){ .study-overview } · [Course project →](index.md#course-project)
{: .study-directions }

??? note "Jump to a lecture"

    **Instrument the workflow and collect evaluation evidence**

    - [LangSmith traces, projects, and data boundaries](01-langsmith-traces-projects-and-data-boundaries.md)
    - [Freeze datasets and validate evaluators](02-freeze-datasets-and-validate-evaluators.md)

    **Evaluate and act on feedback**

    - [Offline experiments and release decisions](03-offline-experiments-and-release-decisions.md)
    - **Online evaluation, annotation, and feedback** (current)

## What you will learn

Sample live behavior, review failures, and turn approved examples into reproducible offline regression tests.

## Keep feedback distinct from a regression fixture

A production report includes a document and a comment from an employee.

Ask a policy owner to verify the failure and create a synthetic case with the same mechanism. Keep the trace under its original access policy.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Sampled production event</li><li>Confirm with reviewer</li><li>Promote a minimized fixture</li></ol>

## How it works

Offline evaluation has known inputs and often reference outputs. Online evaluation uses selected production runs; references may be unavailable. Sample ordinary runs and route selected failures to a reviewer. Separate operational feedback from trusted labels, avoid copying raw sensitive payloads, and document the basis for each approved case. A case is eligible for the next dataset version after review and should be separated from evaluation cases used for current tuning.

### Close the feedback loop without contaminating the test set

An online rule can surface a pattern and send sampled runs for annotation. A reviewer can confirm facts, select a failure category, and approve a minimized reproduction. Capture the reason for promotion and keep personal or tenant-bound information out of portable fixtures. Use a separate development set if you tune against the reproduction. Re-run a frozen holdout and track recurrence on the next version.

### Turn one reviewed trace into a case without keeping its raw input

A stale-revision incident is reviewed by the policy owner, who confirms the current expected source is policy-v3. After minimizing the record, the proposed case retains a synthetic ID and its expected outcome. The unreviewed trace does not join the new dataset.

Confirm that the evaluator can reproduce the issue on the approved fixture. Store the new dataset revision separately from the frozen set used for earlier comparisons, then run both baselines as appropriate. Name the person responsible for checking recurrence so the collected evidence can lead to an operational decision.

## Worked example

A rare stale-source complaint appears in an on-call sample. The reviewer confirms the issue against a dated policy and creates a synthetic regression example with the same failure shape. The trace ID remains useful for investigation without becoming a public test fixture.

### Follow the example

**Given:** Two events enter a review queue. Only one has been confirmed and has an approved synthetic reproduction.

**Walkthrough:** Promote that reproduction to a proposed next dataset revision. Leave the unconfirmed event in review, and keep production trace inputs separate from the dataset.

## Follow the code

[Download the workbook](../../assets/notebooks/langsmith-observability-and-evals.ipynb){ download } and run the earlier cells before this one. Read the inputs and checks before running it. Use the practice below to change one assumption and compare the result.

```python
review_queue = (
    {"trace": "run-007", "policy_owner_confirmed": False, "approved_fixture": None},
    {"trace": "run-011", "policy_owner_confirmed": True,
     "approved_fixture": {"id": "stale-revision", "expected": {"status": "answered", "source": "policy-v3"}}},
)


def promote(queue):
    return tuple(row["approved_fixture"] for row in queue
                 if row["policy_owner_confirmed"] and row["approved_fixture"] is not None)


next_examples = promote(review_queue)
assert len(next_examples) == 1 and "trace" not in next_examples[0]
print("Proposed examples for the next version", next_examples)
```

## Try it yourself

Try promoting an unreviewed case, then a reviewed minimized one. Write down who owns recurrence monitoring.

[Download the workbook](../../assets/notebooks/langsmith-observability-and-evals.ipynb){ download } and run through **Lecture 04** in order. See [Jupyter setup](../../labs/notebooks/index.md#set-up-jupyter) if needed.

??? success "Compare your answer"
    Only the reviewed, minimized example is promoted. Record the evidence and compare it against a frozen regression set before a later rollout.

## Continue

[← Offline experiments and release decisions](03-offline-experiments-and-release-decisions.md) · [Course outline](index.md#course-outline){ .study-overview } · [Course project →](index.md#course-project)
{: .study-directions .study-directions--footer }
