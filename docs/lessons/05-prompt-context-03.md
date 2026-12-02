# Context Construction

**Lesson ID:** `05-prompt-context-03`

## Objective

Assemble instructions, user input, state, evidence, tools, and examples under priority and token constraints.

## Read

- Primary: [Context Construction](../books/05-prompt-and-context-engineering/03-context-construction.md)

## Core concepts

- [context windows](../concepts/cards/context-windows.md)
- [token budgeting](../concepts/cards/token-budgeting.md)
- [ranking](../concepts/cards/ranking.md)

## Exercise

Run the packer twice. Change the budget enough to remove one optional passage, then go below the minimum required size. Record the retained IDs or the failure result.

## Practice

- [Run the matching lab](../labs/0503-context-construction.md).

## Check yourself

1. The required sections alone exceed the budget. What does the packer in the lesson return?
2. Why should the source text be counted using the deployed tokenizer before sizing production context?
3. What should stay fixed when comparing two packing strategies?

??? question "Answer guidance"
    1. It returns no valid packed result. A caller can shorten the request or hand off.
    2. Token counts vary by model and settings, and serialization adds overhead.
    3. Use the same budget, required fields, evidence set, and expected decisions.
