# Model Serving

## Goal

Routed inference with batching, caching, and fallbacks.

## Follow one request

Validate a request → select a model revision → queue it → decode → report latency and outcome.

## Replay a failure

The primary model cannot finish within the deadline.

## Evidence to review

A compatible fallback completes within budget or returns a controlled error. Track first-token latency and completion separately.
