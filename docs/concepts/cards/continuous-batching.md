# Continuous Batching

## Core explanation

Continuous batching schedules active and newly arriving requests together at generation-step boundaries. It changes utilization and queueing, especially when inputs and outputs vary in length.

## Example

When a short request finishes, a new request can occupy its capacity while other requests continue decoding.

## Check your understanding

Report time to first token, inter-token latency and throughput by concurrency and prompt-length cohort.

## When to use

Use when request lengths vary and generation steps leave reusable capacity.

## Limits

Single-request latency benchmarks cannot justify changing a shared scheduler.

## Common failure modes

- Higher throughput conceals increased time to first token for cold requests.

## Implementation check

- Benchmark short and long requests at several arrival rates.


## Related study

- [Run the course practicum](../../courses/reasoning-efficient-inference/index.md)
- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
