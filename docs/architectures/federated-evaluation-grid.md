# Federated Evaluation Grid

## Goal

Slice evals across regions and tenants.

## Follow one request

Distribute versioned evaluation definitions → score local authorized data → return approved aggregates → apply slice gates.

## Replay a failure

One tenant has no examples for a required slice.

## Evidence to review

Report missing coverage explicitly. Preserve the local privacy boundary and hold any release that requires that evidence.
