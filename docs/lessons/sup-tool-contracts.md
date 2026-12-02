# Tool Contracts

**Lesson ID:** `sup-tool-contracts`

## Objective

Design JSON schemas and auth for tools.

## Read

- Primary: [Tool Contracts](../books/07-reasoning-and-tool-use/04-tools-as-capability-boundaries.md)

## Core concepts

- [tool schemas](../concepts/cards/tool-schemas.md)
- [function calling](../concepts/cards/function-calling.md)
- [authorization](../concepts/cards/authorization.md)

## Exercise

Reject one out-of-schema tool call in tests.

## Check yourself

Under the same identity, compare a valid search request with one where the query is a list. The invalid case should return an error before search runs.
