# Enterprise AI Building Blocks

**Lesson ID:** `16-enterprise-architecture-01`

## Objective

Decompose platforms into gateways, model access, retrieval, tool integration, identity, policy, observability, evaluation, and developer experience.

## Read

- Primary: [Enterprise AI Building Blocks](../books/12-cloud-and-enterprise-ai-architecture/01-enterprise-ai-building-blocks.md)

## Core concepts

- [AI gateways](../concepts/cards/ai-gateways.md)
- [model catalog](../concepts/cards/model-catalog.md)
- [shared retrieval](../concepts/cards/shared-retrieval.md)

## Exercise

Map one policy question to the gateway, identity, retrieval, model, and logging components. Mark which component owns each decision before assigning cloud services.

## Practice

- [Run the matching lab](../labs/1201-enterprise-ai-building-blocks.md).

## Check yourself

1. A policy assistant needs identity, search, and generation. Which should you map before choosing products?
2. What keeps a model-adapter replacement from forcing every caller to change?
3. What should a provider-swap test exercise?

??? question "Answer guidance"
    1. Map how the logical components handle each request, data, and failure.
    2. Use a stable interface for requests, responses, and errors.
    3. Run the same allowed and denied requests through both adapters and compare semantics, latency, and failures.
