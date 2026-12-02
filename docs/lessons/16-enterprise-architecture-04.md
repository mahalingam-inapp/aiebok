# Azure Managed AI

**Lesson ID:** `16-enterprise-architecture-04`

## Objective

Map models, ML, search, functions, containers, integration, identity, data, security, and operations to Azure.

## Read

- Primary: [Azure Managed AI](../books/12-cloud-and-enterprise-ai-architecture/04-azure-managed-ai.md)

## Core concepts

- [Azure AI Foundry](../concepts/cards/azure-ai-foundry.md)
- [Azure OpenAI](../concepts/cards/azure-openai.md)
- [Azure AI Search](../concepts/cards/azure-ai-search.md)

## Exercise

Map a group claim to an Azure search filter and test a user removed from that group. Document what remains under the application owner's control.

## Practice

- [Run the matching lab](../labs/1204-azure-managed-ai.md).

## Check yourself

1. An Entra group claim is useful for filtering documents. What check must precede using it?
2. Why avoid placing provider-specific claim names throughout business logic?
3. Which user change should an acceptance test include?

??? question "Answer guidance"
    1. Validate the token and map the trusted claim to the application's authorization rules.
    2. A single adapter can translate claims and reduce the work of migrating identity providers.
    3. Remove a user from an allowed group and verify when access is revoked.
