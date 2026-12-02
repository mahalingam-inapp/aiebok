# Checkpoint Resume

## Situation

A worker writes a laptop assignment and stops before marking the job complete.

## Apply the pattern

Persist the request ID before the write. On restart, look up the destination result under that key and resume after the verified effect.

## Trade-off

This requires a destination lookup or an idempotent write. If neither exists, send unresolved results to a person.

## Check the result

Replay the request after the simulated interruption and count destination records. There should be one.
