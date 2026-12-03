# Intake, baseline, and pilot ownership

<p class="study-position" data-course="enterprise-ai-operating-model" data-lecture="01-intake-baseline-and-pilot-ownership.md">Select the work and design the platform boundary · Lecture 1 of 4</p>

[Course outline](index.md#course-outline){ .study-overview } · [The shared platform and its trust boundaries →](02-the-shared-platform-and-its-trust-boundaries.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Select the work and design the platform boundary**

    - **Intake, baseline, and pilot ownership** (current)
    - [The shared platform and its trust boundaries](02-the-shared-platform-and-its-trust-boundaries.md)

    **Turn evidence into a controlled rollout**

    - [Approval, evidence, and release gates](03-approval-evidence-and-release-gates.md)
    - [Adoption, support, and cost per verified task](04-adoption-support-and-cost-per-verified-task.md)

## What you will learn

Turn an AI proposal into an owned workflow with a measurable baseline and a risk classification.

## Rank the proposal after the owner is named

The reimbursement sponsor shows a large savings estimate, but the intake form has no manual fallback or reviewer.

Return the request with the concrete decisions the sponsor must own. A measurable benefit helps choose among eligible requests.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Proposal and baseline</li><li>Verify ownership, data and manual route</li><li>Admit or return for review</li></ol>

## How it works

Start with the person who does the work and the action they would take from an output. Inventory the data involved, who may see it, and whether the change is reversible. Scores can rank pilot candidates that satisfy the prerequisites. Missing authorization, an unowned decision, or an unresolved data boundary sends a proposal for review before ranking it.

### Make intake a decision you can review

Ask for one ordinary request and one request the workflow should send to a person. Those are more useful than a description like ‘automate policy’. Write down the unit of value, the current process, who owns the outcome, and what data the workflow needs. If the proposal cannot name who corrects a wrong result, send it back with that question. A reusable intake packet helps the next reviewer make the same decision.

### Compare two requests at intake

The policy-help proposal has an owner in Support, approved evidence, and a manual route. It can enter a bounded pilot. The refund proposal estimates eight times as many minutes saved but has no owner, no approved data, and no manual route. Applying refunds also changes payment state and requires review.

Increasing the savings estimate from 800 to 2,000 minutes leaves all four blockers in place. To move the proposal forward, name an owner and propose a bounded first use, such as arranging documents for an authorized reviewer. Show what information the service may read and which role can authorize an actual payment.

## Worked example

HarborLink receives proposals for an internal policy helper and automatic reimbursement approval. Both promise time savings. The policy helper has approved sources and a staffed fallback. The reimbursement proposal can change payments and lacks an accountable reviewer, so it stays in review.

### Follow the example

**Given:** Support could save 100 minutes a week. Payment automation could save 800 minutes but has unapproved data and no manual route.

**Walkthrough:** Admit support to pilot review. Return the payment proposal with its blockers. Rank savings only after ownership, controls and fallback are in place.

## Follow the code

Run this cell in Python 3.10 or later. Read the inputs and checks before running it. Use the practice below to change one assumption and compare the result.

```python
proposals = [
    {"id": "policy-help", "owner": "Support", "approved_data": True,
     "manual_route": True, "changes_payment": False, "minutes_saved": 100},
    {"id": "refund-approval", "owner": None, "approved_data": False,
     "manual_route": False, "changes_payment": True, "minutes_saved": 800},
]


def intake(proposal):
    blockers = [
        name for name, allowed in (
            ("missing owner", proposal["owner"]),
            ("unapproved data", proposal["approved_data"]),
            ("missing manual route", proposal["manual_route"]),
            ("high-impact action requires review", not proposal["changes_payment"]),
        )
        if not allowed
    ]
    return {"status": "review" if blockers else "pilot candidate", "blockers": blockers}


assert intake(proposals[0])["status"] == "pilot candidate"
assert intake(proposals[1])["status"] == "review"
assert intake({**proposals[1], "minutes_saved": 2000}) == intake(proposals[1])
for proposal in proposals:
    print(proposal["id"], intake(proposal))
```

## Try it yourself

Change the predicted savings for the high-impact proposal. Identify what evidence would allow it to re-enter intake.

[Download the workbook](../../assets/notebooks/enterprise-ai-operating-model.ipynb){ download } and run through **Lecture 01** in order. See [Jupyter setup](../../labs/notebooks/index.md#set-up-jupyter) if needed.

??? success "Compare your answer"
    Expected savings do not satisfy an ownership or data gate. Specify a bounded decision, approved inputs, authority, and a manual route.

## Continue

[Course outline](index.md#course-outline){ .study-overview } · [The shared platform and its trust boundaries →](02-the-shared-platform-and-its-trust-boundaries.md)
{: .study-directions .study-directions--footer }
