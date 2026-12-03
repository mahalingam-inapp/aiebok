# 12.1 — Enterprise AI Building Blocks

<p class="study-position" data-course="12-cloud-and-enterprise-ai-architecture" data-lecture="01-enterprise-ai-building-blocks.md">Architecture and trust boundaries · Lecture 1 of 6</p>

[Course outline](index.md#course-outline){ .study-overview } · [Identity, Data, and Trust Boundaries →](02-identity-data-and-trust-boundaries.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Architecture and trust boundaries**

    - **Enterprise AI Building Blocks** (current)
    - [Identity, Data, and Trust Boundaries](02-identity-data-and-trust-boundaries.md)

    **AWS and Azure implementations**

    - [AWS Managed AI](03-aws-managed-ai.md)
    - [Azure Managed AI](04-azure-managed-ai.md)

    **Portability and operating model**

    - [Google Cloud and Portable Patterns](05-google-cloud-and-portable-patterns.md)
    - [Enterprise Operating Model](06-enterprise-operating-model.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/12-cloud-and-enterprise-ai-architecture.ipynb){ download } · Use the exercise under **Lecture 01**.

## Before you begin

- Courses 05–11 or equivalent experience
- Cloud and identity fundamentals
- Architecture documentation

## Why this chapter exists

Decompose platforms into gateways, model access, retrieval, tool integration, identity, policy, observability, evaluation, and developer experience.

## Start with the capabilities the crew needs

A field worker must view current procedures on a weak connection and know which revision they have. The design review starts by comparing three vendor product names.

Draw data, identity, retrieval, and recovery boundaries first. Then map capabilities to products. The weak-connection case may call for a timestamped local view, regardless of which platform serves the assistant.

!!! note "Enduring principle"
    Stable capability boundaries make vendor choices replaceable and governance consistent.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Business workflow</li><li>Identify capability boundaries</li><li>Assign model, data and operations owners</li></ol>

## Core concepts

### Ai Gateways

AI gateways centralize model access with auth, rate limits, logging, routing, and policy enforcement for enterprise teams. See the [Ai Gateways concept card](../../concepts/cards/ai-gateways.md).

**Example:** All Bedrock and OpenAI calls flow through gateway applying PII scrub and budget caps.

**Evidence of understanding:** Block direct model endpoint access; verify 100% traffic appears in gateway logs.

### Model Catalog

Model catalog lists approved models with risk tier, eval status, and allowed use cases for developers. See the [Model Catalog concept card](../../concepts/cards/model-catalog.md).

**Example:** Catalog shows gpt-4o approved tier-2; llama-local approved tier-1 air-gapped only.

**Evidence of understanding:** Reject deployment requests for models not in catalog with approved version.

### Shared Retrieval

Shared retrieval services provide governed indexes, embedding pipelines, and search APIs reused across products. See the [Shared Retrieval concept card](../../concepts/cards/shared-retrieval.md).

**Example:** Enterprise policy index serves HR bot and IT bot with tenant filters from one platform team.

**Evidence of understanding:** Measure index freshness SLA and per-tenant isolation in platform tests.

### Tool Registry

Tool registry catalogs approved agent tools with schemas, owners, and security review status. See the [Tool Registry concept card](../../concepts/cards/tool-registry.md).

**Example:** Registry entry for create_jira_ticket includes schema v2 and pentest date.

**Evidence of understanding:** Agents may only bind tools present in registry with current approval.

### Platform Engineering

Platform engineering builds self-service AI infrastructure—gateways, eval harnesses, templates—so product teams ship faster safely. See the [Platform Engineering concept card](../../concepts/cards/platform-engineering.md).

**Example:** Platform provides RAG starter kit with auth, ingest, eval wired to corporate SSO.

**Evidence of understanding:** Track internal customer time-to-first-production-feature as platform KPI.

## Worked example

**Situation:** An architect must implement the same governed AI capability on different cloud providers without rewriting product logic each migration.

**Baseline:** Vendor-specific SDK calls scattered through application code.

**Application:** Draw logical platform: gateway, model catalog, shared retrieval, tool registry, identity, policy, observability, eval service—name products only after capabilities mapped.

**Test cases:** (1) Normal: swap model provider behind gateway. (2) Boundary: shared retrieval ACL model portable. (3) Adversarial: leaky abstraction hiding provider limits (context size).

**Measurement:** Portability score (# provider-locked calls), time to map architecture on second cloud.

**Design question:** Which capability boundary must stay stable across vendors?

## Worked walkthrough

### Follow one request before naming services

An employee signs in, asks about the travel policy, and expects a source. The gateway identifies the team and applies model-use rules. The retrieval service looks for authorized, current evidence. A model proposes a response, a verifier checks the claim and citation, and approved trace fields record the decision. Each step has an input, an output, and an owner.

A model catalog describes approved routes, allowed data classes, and versions. An adapter wraps provider-specific requests behind an explicit contract. Stable interfaces help replacement, but a new provider can impose different authentication, output semantics, limits, or regions. Test those differences at the adapter boundary.

Proof of the architecture comes from walking a permitted request, a denied request, and a provider failure. Ask where identity was resolved, whether restricted content entered a model call, and who responds if no eligible route remains.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
capabilities = ["gateway", "retrieval", "tool registry", "identity", "observability"]
products = {"aws": "bedrock", "azure": "foundry", "gcp": "vertex"}
for cap in capabilities:
    print(cap, "maps to provider-specific service behind interface")
```

## Engineering practice

Map one policy question to the gateway, identity, retrieval, model, and logging components. Mark which component owns each decision before assigning cloud services.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/12-cloud-and-enterprise-ai-architecture.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 12.1](../../labs/1201-enterprise-ai-building-blocks.md) for the local commands and test scaffold.

## Knowledge check

1. A policy assistant needs identity, search, and generation. Which should you map before choosing products?
2. What keeps a model-adapter replacement from forcing every caller to change?
3. What should a provider-swap test exercise?

??? question "Answer guidance"
    1. Map how the logical components handle each request, data, and failure.
    2. Use a stable interface for requests, responses, and errors.
    3. Run the same allowed and denied requests through both adapters and compare semantics, latency, and failures.

## Failure clinic

**Diagnosis exercise:** What keeps a model-adapter replacement from forcing every caller to change?

??? question "Diagnosis guidance"
    Use a stable interface for requests, responses, and errors.

## Evidence and further study

- Official AWS, Azure, and Google Cloud architecture and service documentation
- Organization security and data-governance standards

## Continue

[Course outline](index.md#course-outline){ .study-overview } · [Identity, Data, and Trust Boundaries →](02-identity-data-and-trust-boundaries.md)
{: .study-directions .study-directions--footer }
