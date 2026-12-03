# 12.4 — Azure Managed AI

<p class="study-position" data-course="12-cloud-and-enterprise-ai-architecture" data-lecture="04-azure-managed-ai.md">AWS and Azure implementations · Lecture 4 of 6</p>

[← AWS Managed AI](03-aws-managed-ai.md) · [Course outline](index.md#course-outline){ .study-overview } · [Google Cloud and Portable Patterns →](05-google-cloud-and-portable-patterns.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Architecture and trust boundaries**

    - [Enterprise AI Building Blocks](01-enterprise-ai-building-blocks.md)
    - [Identity, Data, and Trust Boundaries](02-identity-data-and-trust-boundaries.md)

    **AWS and Azure implementations**

    - [AWS Managed AI](03-aws-managed-ai.md)
    - **Azure Managed AI** (current)

    **Portability and operating model**

    - [Google Cloud and Portable Patterns](05-google-cloud-and-portable-patterns.md)
    - [Enterprise Operating Model](06-enterprise-operating-model.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/12-cloud-and-enterprise-ai-architecture.ipynb){ download } · Use the exercise under **Lecture 04**.

## Before you begin

- Courses 05–11 or equivalent experience
- Cloud and identity fundamentals
- Architecture documentation

## Why this chapter exists

Map models, ML, search, functions, containers, integration, identity, data, security, and operations to Azure.

## Review the person behind each role assignment

An identity integration grants broad access to an operations group that includes short-term vendors. The demo accounts all belonged to permanent staff.

Test real role categories and lifecycle transitions, such as an expiring assignment. Ensure emergency access is auditable and revocable before trusting any platform’s default group mapping.

!!! note "Enduring principle"
    Cloud-native integration can accelerate governance but increases platform coupling.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Azure workload</li><li>Scope a managed identity</li><li>Connect the model endpoint and Search</li><li>Verify telemetry and recovery</li></ol>

## Core concepts

### Azure Ai Foundry

Azure AI Foundry is Microsoft's unified portal for model deployment, fine-tuning, evaluation, and agent tooling integrated with Azure services. See the [Azure Ai Foundry concept card](../../concepts/cards/azure-ai-foundry.md).

**Example:** Deploy GPT-4o mini, run eval flow, and promote to managed endpoint from Foundry pipeline.

**Evidence of understanding:** Trace model from Foundry project through to production endpoint with eval artifact link.

### Azure Openai

Azure OpenAI Service hosts OpenAI models in Azure regions with private networking, content filters, and Entra ID auth. See the [Azure Openai concept card](../../concepts/cards/azure-openai.md).

**Example:** Enterprise chatbot calls gpt-4o in tenant VNet with content safety filters enabled.

**Evidence of understanding:** Verify no traffic bypasses Azure content filter policy on red-team prompt set.

### Azure Ai Search

Azure AI Search provides hybrid lexical-vector search, semantic ranker, and skill pipelines for RAG on Azure. See the [Azure Ai Search concept card](../../concepts/cards/azure-ai-search.md).

**Example:** Indexer pipeline OCRs PDFs, enriches metadata, and indexes vectors for copilot retrieval.

**Evidence of understanding:** Measure indexer lag from blob upload to searchable document against freshness SLA.

### Aks And Functions

AKS and Azure Functions run containerized model servers and event-driven AI glue code on Azure. See the [Aks And Functions concept card](../../concepts/cards/aks-and-functions.md).

**Example:** Function triggers on blob upload; AKS serves GPU embedding model with HPA.

**Evidence of understanding:** Compare cold start and cost for Functions versus always-on AKS for ingest path.

### Entra Id And Monitor

Microsoft Entra ID and Azure Monitor provide identity, RBAC, and observability for Azure AI workloads. See the [Entra Id And Monitor concept card](../../concepts/cards/entra-id-and-monitor.md).

**Example:** Entra groups map to AI Search index ACLs; Monitor alerts on token spike anomalies.

**Evidence of understanding:** Validate disabled Entra user cannot invoke Azure OpenAI within minutes.

## Worked example

**Situation:** Same RAG design must map to Azure for a subsidiary already on Entra ID and Azure AI Search.

**Baseline:** Assume Azure equals AWS with different names.

**Application:** Map to Azure AI Foundry/OpenAI, AI Search, Functions/AKS, Entra ID, Monitor; compare identity integration advantages and coupling risks vs AWS map.

**Test cases:** (1) Normal: Entra-scoped search index. (2) Boundary: hybrid search skill configuration. (3) Adversarial: guest account excessive search permissions.

**Measurement:** Identity integration effort score, feature parity gaps list, migration effort from AWS map.

**Design question:** Which Azure-native integration most reduces custom auth code—and what coupling does it create?

## Worked walkthrough

### Carry trustworthy group membership into a search decision

An employee's identity token contains group information. Verify the token and map the trusted claims to an application authorization rule. Azure AI Search can use filters over the indexed document audience. The application chooses the filter from the verified relationship, rather than taking a group name from a search box.

Separate model access, retrieval, runtime, and monitoring in the diagram. The service may use managed identity for calls to dependencies, while the user still has distinct document permissions. Keep raw provider claim names inside the identity adapter so the rest of the workflow can reason about application scopes.

Test an employee allowed in the old group and the same employee after removal. Check when an old token or cached result expires. Record which control changes and when access is expected to stop. A diagram showing logos alone cannot answer that question.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
integrations = {"identity": "Entra ID", "search": "Azure AI Search", "models": "Azure OpenAI"}
benefit = "group-based ACL on indexes"
coupling = "Entra-specific token claims"
print({"benefit": benefit, "coupling": coupling})
```

## Engineering practice

Map a group claim to an Azure search filter and test a user removed from that group. Document what remains under the application owner's control.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/12-cloud-and-enterprise-ai-architecture.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 12.4](../../labs/1204-azure-managed-ai.md) for the local commands and test scaffold.

## Knowledge check

1. An Entra group claim is useful for filtering documents. What check must precede using it?
2. Why avoid placing provider-specific claim names throughout business logic?
3. Which user change should an acceptance test include?

??? question "Answer guidance"
    1. Validate the token and map the trusted claim to the application's authorization rules.
    2. A single adapter can translate claims and reduce the work of migrating identity providers.
    3. Remove a user from an allowed group and verify when access is revoked.

## Failure clinic

**Diagnosis exercise:** Why avoid placing provider-specific claim names throughout business logic?

??? question "Diagnosis guidance"
    A single adapter can translate claims and reduce the work of migrating identity providers.

## Evidence and further study

- Official AWS, Azure, and Google Cloud architecture and service documentation
- Organization security and data-governance standards

## Continue

[← AWS Managed AI](03-aws-managed-ai.md) · [Course outline](index.md#course-outline){ .study-overview } · [Google Cloud and Portable Patterns →](05-google-cloud-and-portable-patterns.md)
{: .study-directions .study-directions--footer }
