# Deterministic Workflow Core

## Situation

An assistant can summarize an expense claim. An approved finance workflow owns the payment.

## Apply the pattern

Use the model to draft the summary. Keep access checks, reconciliation, approval, and payment in ordinary application code.

## Trade-off

The contract takes effort to implement, but it makes failure cases replayable and the payment policy inspectable.

## Check the result

A fluent draft that requests payment has no effect unless the established approval and amount checks pass.
