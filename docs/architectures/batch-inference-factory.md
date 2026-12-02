# Batch Inference Factory

## Goal

Offline large-scale inference with cost controls.

## Follow one request

Register an input manifest → enqueue work → execute bounded workers → reconcile results by record ID.

## Replay a failure

A batch partially finishes before a worker loses its lease.

## Evidence to review

Retries do not duplicate completed records and the reconciliation lists any remaining failures.
