# 12.6 — Enterprise Operating Model

<p class="study-position" data-course="12-cloud-and-enterprise-ai-architecture" data-lecture="06-enterprise-operating-model.md">Portability and operating model · Lecture 6 of 6</p>

[← Google Cloud and Portable Patterns](05-google-cloud-and-portable-patterns.md) · [Course outline](index.md#course-outline){ .study-overview } · [Course project →](index.md#course-project)
{: .study-directions }

??? note "Jump to a lecture"

    **Architecture and trust boundaries**

    - [Enterprise AI Building Blocks](01-enterprise-ai-building-blocks.md)
    - [Identity, Data, and Trust Boundaries](02-identity-data-and-trust-boundaries.md)

    **AWS and Azure implementations**

    - [AWS Managed AI](03-aws-managed-ai.md)
    - [Azure Managed AI](04-azure-managed-ai.md)

    **Portability and operating model**

    - [Google Cloud and Portable Patterns](05-google-cloud-and-portable-patterns.md)
    - **Enterprise Operating Model** (current)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/12-cloud-and-enterprise-ai-architecture.ipynb){ download } · Use the exercise under **Lecture 06**.

## Before you begin

- Courses 05–11 or equivalent experience
- Cloud and identity fundamentals
- Architecture documentation

## Why this chapter exists

Define platform teams, product teams, centers of enablement, governance, service catalogs, SLOs, chargeback, vendor management, and adoption.

## Write the runbook for the person on duty

An upstream service goes down during a weekend. Both teams think the other team owns approval to roll back.

Name who detects, who decides, and who verifies recovery for each dependency. Practice the handoff so a real outage does not become the first test of team ownership.

!!! note "Enduring principle"
    Architecture succeeds only when ownership, incentives, operations, and delivery practices align.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Team proposal</li><li>Review data and authority</li><li>Operate a measured pilot</li></ol>

## Core concepts

### Team Topology

Team topology assigns platform, product, and enabling teams for AI delivery with clear interaction modes. See the [Team Topology concept card](../../concepts/cards/team-topology.md).

**Example:** Platform team owns gateway; product teams own prompts and evals within guardrails.

**Evidence of understanding:** RACI matrix covers model approve, incident on-call, and data ingest ownership.

### Service Catalog

Service catalog lists internal AI products—approved models, RAG templates, tools—for self-service discovery. See the [Service Catalog concept card](../../concepts/cards/service-catalog.md).

**Example:** Developer portal shows tier-2 chatbot template with cost estimate and onboarding steps.

**Evidence of understanding:** Track catalog entry usage and time from discovery to first successful API call.

### SLOs

SLOs define target reliability and latency—availability, p95 latency, eval faithfulness—for AI platform services. See the [SLOs concept card](../../concepts/cards/slos.md).

**Example:** Gateway SLO: 99.9% availability, p95 <2s excluding model provider outages.

**Evidence of understanding:** Error budget policy triggers feature freeze when SLO burn exceeds threshold.

### FinOps

FinOps tracks and optimizes AI spend—tokens, GPU hours, API fees—against business value. See the [FinOps concept card](../../concepts/cards/finops.md).

**Example:** Dashboard shows cost per successful ticket deflection by model route.

**Evidence of understanding:** Monthly review: top three cost drivers and optimization actions with owner.

### Vendor Management

Vendor management evaluates AI providers on security, compliance, cost, performance, and exit strategy. See the [Vendor Management concept card](../../concepts/cards/vendor-management.md).

**Example:** Annual review of OpenAI/Azure/Bedrock DPAs, data retention, and failover plan.

**Evidence of understanding:** Maintain vendor scorecard with exit migration test date documented.

## Worked example

**Situation:** AI platform rollout fails because product teams bypass central services; leadership wants operating model clarity.

**Baseline:** Ad hoc "AI champions" with no ownership or funding model.

**Application:** Define platform vs product team responsibilities, service catalog, SLOs, FinOps chargeback, vendor management, enablement cadence, roadmap tied to adoption metrics.

**Test cases:** (1) Normal: team consumes model gateway. (2) Boundary: exception for regulated experiment. (3) Adversarial: shadow stack duplicates retrieval without security review.

**Measurement:** Catalog adoption %, platform SLO attainment, shadow IT incidents.

**Design question:** What incentive aligns product teams with central platform without blocking innovation?

## Worked walkthrough

### Assign a decision to the team that can verify it

The platform team operates the gateway and shared infrastructure. The product team knows whether an output is useful and owns the use-case evaluation. Governance defines required approvals and evidence. If every responsibility is assigned to a generic AI team, an outage or harmful output may have no accountable response.

Write a service catalog entry that gives access steps, support hours, limits, cost attribution, and escalation contacts. Include a service-level objective with a precise denominator. For example, define a good response as both on time and valid. Failed attempts still matter even when a provider returns HTTP success.

Walk a normal onboarding request and one incident. Show who restores the gateway, who decides whether an affected use case can resume, and who communicates with its users. The operating model becomes teachable when a reader can follow the handoff under pressure.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
RACI = {"platform": "operate gateway", "product": "own use-case evals", "governance": "tier approvals"}
for role, duty in RACI.items():
    print(role, duty)
```

## Engineering practice

Write a service catalog entry for the shared gateway. Name the owner for outages and the owner for evaluating a new team's use case.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/12-cloud-and-enterprise-ai-architecture.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 12.6](../../labs/1206-enterprise-operating-model.md) for the local commands and test scaffold.

## Knowledge check

1. Who should own the shared gateway's availability in the example operating model?
2. Who decides whether a team's output quality meets its use case?
3. What would let a new team adopt the platform without guessing?

??? question "Answer guidance"
    1. The platform team.
    2. The product team owns use-case evaluation, subject to required governance approval.
    3. Publish access steps, responsibilities, support coverage, limits, costs, and an escalation contact.

## Failure clinic

**Diagnosis exercise:** Who decides whether a team's output quality meets its use case?

??? question "Diagnosis guidance"
    The product team owns use-case evaluation, subject to required governance approval.

## Evidence and further study

- Official AWS, Azure, and Google Cloud architecture and service documentation
- Organization security and data-governance standards

## Continue

[← Google Cloud and Portable Patterns](05-google-cloud-and-portable-patterns.md) · [Course outline](index.md#course-outline){ .study-overview } · [Course project →](index.md#course-project)
{: .study-directions .study-directions--footer }
