# Observability Traces

## Situation

A single request fetches a policy, drafts text, then fails citation validation.

## Apply the pattern

Assign one request ID and separate retrieval, generation, and validation stages. Record source and configuration IDs where permitted.

## Trade-off

A trace is useful only if stages can be joined. Keep private source text out of exports unless specifically approved.

## Check the result

The trace names validation as the first failed stage, while retaining enough version information to replay the case.
