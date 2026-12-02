# Specification-Driven Development

**Lesson ID:** `10-ai-software-engineering-02`

## Objective

Translate intent into functional, prompt, tool, agent, data, safety, and evaluation specifications with acceptance criteria.

## Read

- Primary: [Specification-Driven Development](../books/09-ai-software-and-product-engineering/02-specification-driven-development.md)

## Core concepts

- [functional specifications](../concepts/cards/functional-specifications.md)
- [acceptance criteria](../concepts/cards/acceptance-criteria.md)
- [prompt specs](../concepts/cards/prompt-specs.md)

## Exercise

Add a missing-evidence acceptance example to the workbook. Show a permissive implementation failing it and a conservative implementation passing it.

## Practice

- [Run the matching lab](../labs/0902-specification-driven-development.md).

## Check yourself

1. A requirement says to refuse approvals without evidence. What sample would make it testable?
2. Where do accepted input types and permission rules belong?
3. How would you tell the test is capable of failing?

??? question "Answer guidance"
    1. Provide a request with missing supporting records and expect a review outcome with no write.
    2. In the validated tool or API contract and its enforcement.
    3. Run it against an intentionally incorrect implementation that approves the unsupported request.
