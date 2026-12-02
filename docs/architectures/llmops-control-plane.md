# LLMOps Control Plane

## Goal

Tracing, canaries, rollback, and FinOps.

## Follow one request

Register a revision → compare evaluation evidence → release to a cohort → inspect telemetry → promote or restore.

## Replay a failure

A canary has stable overall latency but fails a required workload slice.

## Evidence to review

The slice rule holds the release and a known request passes after restoration.
