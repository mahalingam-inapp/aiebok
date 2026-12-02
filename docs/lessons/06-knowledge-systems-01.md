# Knowledge Outside the Model

**Lesson ID:** `06-knowledge-systems-01`

## Objective

Decide among direct context, search, databases, knowledge graphs, RAG, fine-tuning, and deterministic rules.

## Read

- Primary: [Knowledge Outside the Model](../books/06-knowledge-and-retrieval-systems/01-knowledge-outside-the-model.md)

## Core concepts

- [knowledge freshness](../concepts/cards/knowledge-freshness.md)
- [grounding](../concepts/cards/grounding.md)
- [structured data](../concepts/cards/structured-data.md)

## Exercise

Match three requests to data sources: today's count, the exact page of a handbook, and a friendlier draft. Explain what would make each answer checkable.

## Practice

- [Run the matching lab](../labs/0601-knowledge-outside-the-model.md).

## Check yourself

1. A user asks for today's headcount. What kind of source supports that answer?
2. For a citation to the exact policy page, what must retrieval preserve?
3. Which option would you try for tone when policy facts are already correct?

??? question "Answer guidance"
    1. Use an authorized query to the current system of record.
    2. Preserve the document revision and page or passage locator.
    3. Start with a prompt and examples, then measure whether the behavior warrants training.
