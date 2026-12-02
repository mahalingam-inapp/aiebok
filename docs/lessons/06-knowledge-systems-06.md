# Advanced and Enterprise RAG

**Lesson ID:** `06-knowledge-systems-06`

## Objective

Study graph, multi-hop, adaptive, and agentic retrieval together with tenancy, freshness, security, resilience, and cost.

## Read

- Primary: [Advanced and Enterprise RAG](../books/06-knowledge-and-retrieval-systems/06-advanced-and-enterprise-rag.md)

## Core concepts

- [Graph RAG](../concepts/cards/graph-rag.md)
- [multi-hop retrieval](../concepts/cards/multi-hop-retrieval.md)
- [adaptive RAG](../concepts/cards/adaptive-rag.md)

## Exercise

Use the single-limit and tenure-dependent questions from the demo. Compare the chosen route and cost and specify a case where the cheap route should hand off.

## Practice

- [Run the matching lab](../labs/0606-advanced-and-enterprise-rag.md).

## Check yourself

1. A policy question needs both a tenure rule and a carryover limit. Why might the simple path fail?
2. Which comparison would justify routing just those questions to the more expensive path?
3. What condition must both paths enforce before generation?

??? question "Answer guidance"
    1. One retrieved passage may supply only one of the two facts.
    2. Check both paths on the same single-source and multi-source questions, measuring answer support and extra cost.
    3. Use only evidence the requester is authorized to see.
