# Structured Generation

**Lesson ID:** `05-prompt-context-02`

## Objective

Use schemas, constrained decoding, validation, repair, retries, and typed application boundaries.

## Read

- Primary: [Structured Generation](../books/05-prompt-and-context-engineering/02-structured-generation.md)

## Core concepts

- [JSON Schema](../concepts/cards/json-schema.md)
- [structured output](../concepts/cards/structured-output.md)
- [validation](../concepts/cards/validation.md)

## Exercise

Run the validator against a valid response, invalid JSON, and a wrong field type. Add a valid value with a wrong source and identify the separate factual check it needs.

## Practice

- [Run the matching lab](../labs/0502-structured-generation.md).

## Check yourself

1. A response is valid JSON but gives a date as a list. Which check catches it?
2. The date is a string but conflicts with the policy. Which check catches that?
3. What should happen when a bounded repair cannot produce a valid result?

??? question "Answer guidance"
    1. Validate against the output schema.
    2. Compare the parsed value with the authoritative policy. A type check cannot establish factual support.
    3. Return a failure or review outcome and avoid applying the invalid response.
