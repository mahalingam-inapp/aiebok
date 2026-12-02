# Document Version Pin

## Situation

Two versions of an expense policy give different deadlines.

## Apply the pattern

Store the revision used in each request and attach the precise source to the claim. Resolve which revision is effective before retrieval.

## Trade-off

Pinning supports reproduction, but a superseded revision should not silently become the default. Handle pending updates explicitly.

## Check the result

A fresh request uses the current revision. Replaying a historical evaluation can identify the earlier revision without treating it as today's policy.
