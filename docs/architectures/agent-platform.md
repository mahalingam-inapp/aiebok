# Agent Platform

## Goal

Bounded agents with tools, checkpoints, and approval gates.

## Follow one request

Accept a bounded goal → persist a plan → check approval → run a permitted tool → record its result.

## Replay a failure

A worker restarts just after the tool applies an effect.

## Evidence to review

The stored state resumes the same step, and a stable request key yields exactly one destination record.
