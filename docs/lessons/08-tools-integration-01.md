# Tools as Capability Boundaries

**Lesson ID:** `08-tools-integration-01`

## Objective

Design typed tools, schemas, descriptions, errors, timeouts, idempotency, permissions, and audit records.

## Read

- Primary: [Tools as Capability Boundaries](../books/07-reasoning-and-tool-use/04-tools-as-capability-boundaries.md)

## Core concepts

- [function calling](../concepts/cards/function-calling.md)
- [tool schemas](../concepts/cards/tool-schemas.md)
- [idempotency](../concepts/cards/idempotency.md)

## Exercise

Replay the read-only search tool with a valid string, a blank string, and a list. Record where shape validation rejects a case and describe the separate access check.

## Practice

- [Run the matching lab](../labs/0704-tools-as-capability-boundaries.md).

## Check yourself

1. The search tool needs a nonempty query string. What should happen to a blank or missing value?
2. If the query is valid but the user lacks access, does passing validation allow the call?
3. How do you prevent a stalled tool from consuming the entire workflow deadline?

??? question "Answer guidance"
    1. Return a validation error before searching.
    2. No. Validate input shape and enforce the permission separately.
    3. Set a per-call timeout and a total deadline. Return a bounded failure or handoff when the budget is exhausted.
