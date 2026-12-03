# Approval, evidence, and release gates

<p class="study-position" data-course="enterprise-ai-operating-model" data-lecture="03-approval-evidence-and-release-gates.md">Turn evidence into a controlled rollout · Lecture 3 of 4</p>

[← The shared platform and its trust boundaries](02-the-shared-platform-and-its-trust-boundaries.md) · [Course outline](index.md#course-outline){ .study-overview } · [Adoption, support, and cost per verified task →](04-adoption-support-and-cost-per-verified-task.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Select the work and design the platform boundary**

    - [Intake, baseline, and pilot ownership](01-intake-baseline-and-pilot-ownership.md)
    - [The shared platform and its trust boundaries](02-the-shared-platform-and-its-trust-boundaries.md)

    **Turn evidence into a controlled rollout**

    - **Approval, evidence, and release gates** (current)
    - [Adoption, support, and cost per verified task](04-adoption-support-and-cost-per-verified-task.md)

## What you will learn

Write a release contract with a fixed comparison, a critical slice, an approval record, and a rollback owner.

## A scorecard changes the release decision

A candidate fixes a stale policy answer and accidentally answers a restricted request.

Review the critical checks and store the exact candidate revision beside the outcome. Have the on-call lead demonstrate the manual route.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Candidate and approval revision</li><li>Check overall and critical results</li><li>Hold or allow reviewed rollout</li></ol>

## How it works

Use a fixed set of representative cases with outcomes that an owner can verify. Combine a minimum quality threshold with critical checks, such as trace data controls or authorized source selection. Treat missing evidence as a hold. Bind an approval to the release candidate and evaluation snapshot. Retain a previous version and demonstrate the manual fallback before opening a wider cohort.

### Ask what changed before asking who approved it

Store model, prompt, data and evaluation revisions in the release record. An approver may accept a precise experiment today. If a fallback or dataset changes tomorrow, decide whether the same evidence still applies. A shadow run can expose real traffic patterns while leaving the existing workflow in charge. Treat the shadow plan itself as an approved data use and verify that the stable route continues to work.

### Hold the release after one critical case fails

A release has 11 routine passes and one failed critical case. Its overall rate is about 92%, above the illustrative 90% gate. The critical requirement still holds the release. Removing the failed row leaves no tested critical case and also results in a hold. Record those two reasons distinctly in the review evidence.

If all cases pass, approval still has to name the candidate. An approval for r1 cannot release r2 in the fixture. The reviewer should be able to find the critical case, the result, the candidate revision, and the next owner without referring to a separate conversation.

## Worked example

A new configuration improves eleven out of twelve cases but fails a cross-team source check. The reviewer holds release and retains the previous version, even if overall quality improves.

### Follow the example

**Given:** The candidate passes 11 routine cases and fails the only critical case. An earlier revision still has approval.

**Walkthrough:** Hold the candidate. A high aggregate score and old approval do not satisfy the critical gate. The stable revision and manual route remain available.

## Follow the code

[Download the workbook](../../assets/notebooks/enterprise-ai-operating-model.ipynb){ download } and run the earlier cells before this one. Read the inputs and checks before running it. Use the practice below to change one assumption and compare the result.

```python
def gate(results, release_revision, approved_revision, threshold=0.9):
    critical = [passed for is_critical, passed in results if is_critical]
    if not critical or not all(critical):
        return "hold: missing or failed critical coverage"
    if sum(passed for _, passed in results) / len(results) < threshold:
        return "hold: overall quality below threshold"
    if approved_revision != release_revision:
        return "hold: missing revision approval"
    return "eligible for reviewed rollout"


good = [(False, True)] * 11 + [(True, True)]
assert gate(good, "r2", "r1").startswith("hold")
assert gate(good, "r2", "r2") == "eligible for reviewed rollout"
print(gate(good[:-1] + [(True, False)], "r2", "r2"))
print(gate(good[:-1], "r2", "r2"))
```

## Try it yourself

Report the gate result with a failed critical case and then with no critical cases at all.

[Download the workbook](../../assets/notebooks/enterprise-ai-operating-model.ipynb){ download } and run through **Lecture 03** in order. See [Jupyter setup](../../labs/notebooks/index.md#set-up-jupyter) if needed.

??? success "Compare your answer"
    Both are holds. Record the reason, the responsible owner, and what evidence a reviewer needs before approving a new revision.

## Continue

[← The shared platform and its trust boundaries](02-the-shared-platform-and-its-trust-boundaries.md) · [Course outline](index.md#course-outline){ .study-overview } · [Adoption, support, and cost per verified task →](04-adoption-support-and-cost-per-verified-task.md)
{: .study-directions .study-directions--footer }
