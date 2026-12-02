# Edge AI Deployment

## Goal

Quantized models on constrained devices.

## Follow one request

Collect an input locally → run the compressed model → record latency and confidence → hand off when uncertain.

## Replay a failure

The device reaches its memory or thermal limit during sustained work.

## Evidence to review

Measure peak memory and latency under load, verify the fallback, and compare quality with the baseline on matched inputs.
