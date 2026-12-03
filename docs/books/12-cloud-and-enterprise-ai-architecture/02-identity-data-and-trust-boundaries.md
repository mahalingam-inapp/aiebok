# 12.2 — Identity, Data, and Trust Boundaries

<p class="study-position" data-course="12-cloud-and-enterprise-ai-architecture" data-lecture="02-identity-data-and-trust-boundaries.md">Architecture and trust boundaries · Lecture 2 of 6</p>

[← Enterprise AI Building Blocks](01-enterprise-ai-building-blocks.md) · [Course outline](index.md#course-outline){ .study-overview } · [AWS Managed AI →](03-aws-managed-ai.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Architecture and trust boundaries**

    - [Enterprise AI Building Blocks](01-enterprise-ai-building-blocks.md)
    - **Identity, Data, and Trust Boundaries** (current)

    **AWS and Azure implementations**

    - [AWS Managed AI](03-aws-managed-ai.md)
    - [Azure Managed AI](04-azure-managed-ai.md)

    **Portability and operating model**

    - [Google Cloud and Portable Patterns](05-google-cloud-and-portable-patterns.md)
    - [Enterprise Operating Model](06-enterprise-operating-model.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/12-cloud-and-enterprise-ai-architecture.ipynb){ download } · Use the exercise under **Lecture 02**.

## Before you begin

- Courses 05–11 or equivalent experience
- Cloud and identity fundamentals
- Architecture documentation

## Why this chapter exists

Apply authentication, authorization, tenancy, secrets, encryption, residency, lineage, and audit to AI data flows.

## Permissions need to travel with the data

A shared policy index serves managers and contractors. A contractor’s result should never depend on a policy document they cannot read.

Propagate caller, role, and source access into retrieval and testing. Check the same question for distinct roles and verify logs and caches keep the boundary too.

!!! note "Enduring principle"
    A model call does not suspend ordinary identity and data-security requirements.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Caller identity</li><li>Verify policy</li><li>Fetch only authorized evidence</li><li>Record access decision</li></ol>

## Core concepts

### Identity

Identity establishes who users and services are—SSO, service principals, workload identity—for AI data access. See the [Identity concept card](../../concepts/cards/identity.md).

**Example:** Employee SSO identity flows to retrieval filters and audit logs on every query.

**Evidence of understanding:** Verify deprovisioned user loses model and index access within one hour.

### Authorization

Authorization ensures retrieved and acted-upon data respects user permissions—not just authentication. RAG without authZ leaks restricted documents into answers. See the [Authorization concept card](../../concepts/cards/authorization.md).

**Example:** An employee should not retrieve executive compensation docs via semantic search without role checks.

**Evidence of understanding:** Run queries as low-privilege users and confirm zero restricted chunks appear in context.

### Multi-Tenancy

Multi-tenancy isolates customer data, indexes, quotas, and configs in shared AI platforms. See the [Multi-Tenancy concept card](../../concepts/cards/multi-tenancy.md).

**Example:** Tenant A embeddings never appear in Tenant B vector search results.

**Evidence of understanding:** Cross-tenant penetration tests must return zero data leaks.

### Data Residency

Data residency restricts processing and storage to approved geographic regions for legal compliance. See the [Data Residency concept card](../../concepts/cards/data-residency.md).

**Example:** EU customer prompts and indexes stay in eu-west inference and storage only.

**Evidence of understanding:** Validate data plane region tags on every storage and inference resource.

### Audit

Audit logs record who accessed which models, documents, and tools with immutable retention for compliance. See the [Audit concept card](../../concepts/cards/audit.md).

**Example:** Log entry: user, query hash, retrieved doc IDs, model version, timestamp.

**Evidence of understanding:** Simulate auditor request; produce complete trail for sample user within SLA.

## Worked example

**Situation:** Enterprise assistant crosses HR data, IT tickets, and manager identity—auditors ask who can see what at each hop.

**Baseline:** Single shared API key to all backend services.

**Application:** Threat-model flows with authentication, authorization, tenancy, encryption in transit/at rest, residency, lineage, audit logs on model and retrieval calls.

**Test cases:** (1) Normal: employee accesses own onboarding status. (2) Boundary: manager views direct report. (3) Adversarial: confused deputy via tool using admin credentials.

**Measurement:** Unauthorized access test pass rate, audit log completeness, data residency compliance checklist.

**Design question:** Where must authorization occur—in the model prompt or at each tool/data boundary?

## Worked walkthrough

### Trace when identity becomes a document decision

Alice authenticates successfully in Team A. That gives the application a verified identity. It does not allow her to read Team B's documents. Resolve her team and permissions using the trusted identity context and check each candidate source before returning evidence.

Retain the caller scope or a reference to it across the gateway, search, and service invocation. A tool may have its own resource policy and may be serving a different set of tenants. Credentials that permit the service to call a dependency do not by themselves permit a user to see every record the dependency holds.

For one permitted and one denied query, draw where authorization occurs and what information remains in logs. Check residency and retention for generated output and telemetry as well as source content. Then repeat the denied case with cached data to ensure the same restrictions still apply.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
boundaries = ["user->gateway", "gateway->retrieval", "tool->HR API"]
for b in boundaries:
    print(b, "requires authZ check")
```

## Engineering practice

Draw Alice's permitted and denied query paths across two teams. Show where authentic identity is checked and where the source decision is enforced.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/12-cloud-and-enterprise-ai-architecture.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 12.2](../../labs/1202-identity-data-and-trust-boundaries.md) for the local commands and test scaffold.

## Knowledge check

1. Alice signs in successfully. Does that entitle her to view another team's policy?
2. Where should tenancy filters get their team identifier?
3. What should a cross-team test confirm?

??? question "Answer guidance"
    1. No. Authentication establishes identity. Authorization checks access.
    2. Derive it from server-verified identity and policy, not from free-form user input.
    3. An authorized request returns its team's document and cannot see the other team's evidence.

## Failure clinic

**Diagnosis exercise:** Where should tenancy filters get their team identifier?

??? question "Diagnosis guidance"
    Derive it from server-verified identity and policy, not from free-form user input.

## Evidence and further study

- Official AWS, Azure, and Google Cloud architecture and service documentation
- Organization security and data-governance standards

## Continue

[← Enterprise AI Building Blocks](01-enterprise-ai-building-blocks.md) · [Course outline](index.md#course-outline){ .study-overview } · [AWS Managed AI →](03-aws-managed-ai.md)
{: .study-directions .study-directions--footer }
