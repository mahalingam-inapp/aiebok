# Output Schema Repair

## Situation

A model returns a date as a list. The caller expects a string in a fixed format.

## Apply the pattern

Validate the schema. If a repair is permitted, pass back the specific validation error and allow a bounded number of retries.

## Trade-off

A repaired shape cannot establish a factual date. Check it independently against the source.

## Check the result

The invalid input is never written. A valid typed result advances only if the separate source check passes.
