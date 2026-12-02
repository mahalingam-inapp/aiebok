# Schema-First Tools

## Situation

A local search tool expects a nonempty string. It receives a list in one test and a valid query from an unauthorized caller in another.

## Apply the pattern

Validate the shape before hitting the search implementation. Enforce caller scope as a separate decision at the service boundary.

## Trade-off

Schemas make malformed input visible. Permission checks and timeout handling still need explicit tests.

## Check the result

The malformed input fails validation, the denied call returns no data, and an allowed query returns only authorized records.
