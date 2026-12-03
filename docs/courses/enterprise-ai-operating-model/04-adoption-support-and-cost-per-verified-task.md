# Adoption, support, and cost per verified task

<p class="study-position" data-course="enterprise-ai-operating-model" data-lecture="04-adoption-support-and-cost-per-verified-task.md">Turn evidence into a controlled rollout · Lecture 4 of 4</p>

[← Approval, evidence, and release gates](03-approval-evidence-and-release-gates.md) · [Course outline](index.md#course-outline){ .study-overview } · [Course project →](index.md#course-project)
{: .study-directions }

??? note "Jump to a lecture"

    **Select the work and design the platform boundary**

    - [Intake, baseline, and pilot ownership](01-intake-baseline-and-pilot-ownership.md)
    - [The shared platform and its trust boundaries](02-the-shared-platform-and-its-trust-boundaries.md)

    **Turn evidence into a controlled rollout**

    - [Approval, evidence, and release gates](03-approval-evidence-and-release-gates.md)
    - **Adoption, support, and cost per verified task** (current)

## What you will learn

Measure whether an enabled team completes work more usefully and what that costs after review.

## The service bill falls and review time rises

The candidate is cheap to call, but the help desk spends another hour reviewing its drafts.

Compare costs per verified task rather than per model call. Give the reviewer time and a named support owner before expanding the cohort.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Cohort usage, spend and review time</li><li>Calculate cost per verified task</li><li>Decide whether to expand</li></ol>

## How it works

Track intended workflows that reach verified completion, review time, escalation load, and adoption by cohort. Count staff effort and service spend with a consistent denominator. Separate seats, requests and successful tasks. Revisit permissions, exception requests, and the support rota before increasing access. Document when to retire the pilot if demand or evidence does not justify operation.

### Give usage a meaningful denominator

Count staff who can use the workflow, staff or tasks that actually use it, and outcomes people verified. Compare total service costs and review time across the same task boundary. Track costs per team and review load before deciding how to allocate funding. If quality holds but adoption falls, interview the people relying on the old route and check which requests the new one can handle.

### Compare cost after counting review

The stable cohort attempts 70 of 100 eligible tasks and verifies 60. Its service cost is 80 and review takes 30 minutes. At a labor rate of 60 per hour, that is 110/60 or about 1.83 per verified task. The candidate attempts 80, verifies 75, and spends 50 in service cost and 90 in review. Its comparable cost is 140/75 or about 1.87.

The candidate handles more attempts and finishes more verified work. It also costs slightly more per verified result at this labor rate. Identify the extra review step before deciding whether to expand. Funding may still make sense if the added verified work justifies its cost and the critical requirements pass.

## Worked example

A cheaper model serves more requests but requires repeated manual corrections. A pilot with a higher endpoint bill can cost less per verified task once the reviewer time is included.

### Follow the example

**Given:** The stable cohort verifies 60 tasks for $80 plus 30 reviewer minutes. The candidate verifies 75 for $50 plus 90 minutes. Reviewer time costs $1 per minute.

**Walkthrough:** Stable costs about $1.83 per verified task. The candidate costs about $1.87. Investigate the review work before expanding access even though more candidate tasks were attempted.

## Follow the code

[Download the workbook](../../assets/notebooks/enterprise-ai-operating-model.ipynb){ download } and run the earlier cells before this one. Read the inputs and checks before running it. Use the practice below to change one assumption and compare the result.

```python
cohorts = {
    "stable": {"eligible": 100, "attempted": 70, "verified": 60, "service_cost": 80, "review_minutes": 30},
    "candidate": {"eligible": 100, "attempted": 80, "verified": 75, "service_cost": 50, "review_minutes": 90},
}


def cost_per_verified(cohort, hourly_rate=60):
    labor = cohort["review_minutes"] * hourly_rate / 60
    return (cohort["service_cost"] + labor) / cohort["verified"] if cohort["verified"] else None


for name, cohort in cohorts.items():
    print(name, "adoption", cohort["attempted"] / cohort["eligible"],
          "cost per verified task", round(cost_per_verified(cohort), 2))
assert cost_per_verified(cohorts["candidate"]) > cost_per_verified(cohorts["stable"])
```

## Try it yourself

Change the review minutes in the candidate. State the adoption or funding decision and the evidence that might change it.

[Download the workbook](../../assets/notebooks/enterprise-ai-operating-model.ipynb){ download } and run through **Lecture 04** in order. See [Jupyter setup](../../labs/notebooks/index.md#set-up-jupyter) if needed.

??? success "Compare your answer"
    Account for the same kinds of labor and service cost in both cohorts. A lower cost per verified task does not replace the quality and adoption gates.

## Continue

[← Approval, evidence, and release gates](03-approval-evidence-and-release-gates.md) · [Course outline](index.md#course-outline){ .study-overview } · [Course project →](index.md#course-project)
{: .study-directions .study-directions--footer }
