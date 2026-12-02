# Request Idempotency

## Situation

The same accepted intake event arrives twice because its first acknowledgement was lost.

## Apply the pattern

Validate the event before reserving its stable request ID. Apply the change and record the result with a durable uniqueness guarantee.

## Trade-off

Coordinate retention with the maximum replay window. A repeated ID with different contents needs a conflict result.

## Check the result

A valid replay returns the original result. A malformed event cannot consume the ID for a later valid one.
