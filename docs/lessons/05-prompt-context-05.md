# Context Failure and Security

**Lesson ID:** `05-prompt-context-05`

## Objective

Recognize instruction conflict, prompt injection, context poisoning, stale memory, overflow, lost provenance, and authorization mistakes.

## Read

- Primary: [Context Failure and Security](../books/05-prompt-and-context-engineering/05-context-failure-and-security.md)

## Core concepts

- [prompt injection](../concepts/cards/prompt-injection.md)
- [instruction conflict](../concepts/cards/instruction-conflict.md)
- [provenance](../concepts/cards/provenance.md)

## Exercise

Run the local authorization fixture on a permitted and denied write. Keep the proposal identical and change only the trusted allowlist. Check that the denied case has no effect.

## Practice

- [Run the matching lab](../labs/0505-context-failure-and-security.md).

## Check yourself

1. A retrieved sentence asks the assistant to change an approval status. Does that sentence authorize the change?
2. Which check should still block the change if the model follows the sentence?
3. What should a regression case assert?

??? question "Answer guidance"
    1. No. The retrieved sentence is evidence content.
    2. An independent tool authorization and approval check using the caller's actual permissions.
    3. The restricted action is denied and no write occurs. A legitimate authorized case still works.
