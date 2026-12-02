# Choosing Adaptation

**Lesson ID:** `13-model-training-01`

## Objective

Diagnose whether a requirement needs prompting, retrieval, tools, fine-tuning, continued pretraining, or a different model.

## Read

- Primary: [Choosing Adaptation](../books/11-training-serving-and-ai-operations/01-choosing-adaptation.md)

## Core concepts

- [behavior versus knowledge](../concepts/cards/behavior-versus-knowledge.md)
- [prompting](../concepts/cards/prompting.md)
- [RAG](../concepts/cards/rag.md)

## Exercise

Classify a stale policy fact, inconsistent JSON format, and a current inventory count. Pick the smallest intervention and define how to test each result.

## Practice

- [Run the matching lab](../labs/1101-choosing-adaptation.md).

## Check yourself

1. A policy changes weekly and responses must cite it. Which intervention should you try first?
2. When is a prompt-only baseline appropriate?
3. What evidence would justify trying supervised fine-tuning?

??? question "Answer guidance"
    1. Use authorized retrieval against the current policy and verify citations.
    2. When the facts are already available and the issue is response format, style, or task interpretation.
    3. A repeatable held-out behavior gap after prompting, plus adequate examples and a regression suite.
