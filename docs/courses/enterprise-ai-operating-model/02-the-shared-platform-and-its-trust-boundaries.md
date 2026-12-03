# The shared platform and its trust boundaries

<p class="study-position" data-course="enterprise-ai-operating-model" data-lecture="02-the-shared-platform-and-its-trust-boundaries.md">Select the work and design the platform boundary · Lecture 2 of 4</p>

[← Intake, baseline, and pilot ownership](01-intake-baseline-and-pilot-ownership.md) · [Course outline](index.md#course-outline){ .study-overview } · [Approval, evidence, and release gates →](03-approval-evidence-and-release-gates.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Select the work and design the platform boundary**

    - [Intake, baseline, and pilot ownership](01-intake-baseline-and-pilot-ownership.md)
    - **The shared platform and its trust boundaries** (current)

    **Turn evidence into a controlled rollout**

    - [Approval, evidence, and release gates](03-approval-evidence-and-release-gates.md)
    - [Adoption, support, and cost per verified task](04-adoption-support-and-cost-per-verified-task.md)

## What you will learn

Specify a supported path for teams to use approved models, scoped evidence and centrally managed telemetry.

## The shared gateway serves teams with different records

Claims and support share approved model access. The support test fixture accidentally includes a claims evidence ID.

Test the authorization where evidence is read. The gateway's approved model list answers a different question from who can read a source.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Trusted team, endpoint and source</li><li>Check endpoint and evidence separately</li><li>Export controlled outcome</li></ol>

## How it works

A shared platform can give teams an approved model gateway, environment-specific identity, source access policies, and trace defaults. A gateway may enforce provider policy and budgets. An observability project supports investigation and is not the production authorization layer. A team still owns the user workflow, labels, and rollback. Re-evaluate permissions at the data or tool boundary using trusted identity.

### Draw the route a request actually takes

Separate the caller's identity from the model's service identity. For a model-backed lookup, both the gateway and data service may enforce policy, but they protect different resources. Verify that evidence is scoped before ranking, and that the chosen provider is approved for the environment. Keep budget limits and telemetry rules versioned. Teams can then use the same supported integration and still own their workflows.

### Apply two independent permissions to one support request

Start with a Support caller, the stable model, and the Support policy. The fixture returns allowed. Keep everything else fixed and substitute a Claims policy. The result is source_denied. Restore the Support source and choose an unapproved model. The result is unapproved_model.

These outcomes belong to different owners. The model catalog owner approves model routes, and the data owner defines who can see a policy. Retain controlled outcome codes for diagnosis. In a deployed service, check the approved access and retention of those records and keep restricted policy content out of them.

## Worked example

A claims team and the support desk share one gateway. Each request carries a trusted team identity. The gateway can choose approved model endpoints, while the evidence service rejects source records owned by another team before ranking.

### Follow the example

**Given:** The support team chooses an approved endpoint and requests a source owned by claims.

**Walkthrough:** The model check passes. The evidence check returns source_denied. Export that controlled outcome, while the restricted record stays inside the data boundary.

## Follow the code

[Download the workbook](../../assets/notebooks/enterprise-ai-operating-model.ipynb){ download } and run the earlier cells before this one. Read the inputs and checks before running it. Use the practice below to change one assumption and compare the result.

```python
catalog = {
    "desk-public-policy": {"team": "support", "kind": "approved_policy"},
    "claims-review": {"team": "claims", "kind": "approved_policy"},
}
approved_models = frozenset({"model-stable", "model-candidate"})


def route(trusted_team, model, source):
    record = catalog.get(source)
    if model not in approved_models:
        return {"outcome": "unapproved_model"}
    if record is None or record["team"] != trusted_team:
        return {"outcome": "source_denied"}
    return {"outcome": "allowed"}


assert route("support", "model-stable", "claims-review")["outcome"] == "source_denied"
assert route("support", "external-model", "desk-public-policy")["outcome"] == "unapproved_model"
assert route("support", "model-stable", "desk-public-policy")["outcome"] == "allowed"
print("Gateway trace fields", route("support", "model-stable", "desk-public-policy"))
```

## Try it yourself

Try a foreign source, an unknown provider, and a valid request. Separate the allowed telemetry from restricted source content.

[Download the workbook](../../assets/notebooks/enterprise-ai-operating-model.ipynb){ download } and run through **Lecture 02** in order. See [Jupyter setup](../../labs/notebooks/index.md#set-up-jupyter) if needed.

??? success "Compare your answer"
    Deny both cross-team evidence and an unapproved model. Successful and denied requests can use the same minimal telemetry schema.

## Continue

[← Intake, baseline, and pilot ownership](01-intake-baseline-and-pilot-ownership.md) · [Course outline](index.md#course-outline){ .study-overview } · [Approval, evidence, and release gates →](03-approval-evidence-and-release-gates.md)
{: .study-directions .study-directions--footer }
