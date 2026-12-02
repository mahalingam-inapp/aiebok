# Expert Parallelism

## Core explanation

Expert parallelism places different feed-forward experts on different devices. Routed activations travel to the selected expert and back, so communication and the slowest rank can dominate a step.

## Example

A rank running rare experts has spare capacity while a remote rank serving a popular expert is saturated.

## Check your understanding

Compare traffic, per-rank load, queueing and p95 latency at fixed batch and sequence lengths.

## When to use

Use when a device cannot efficiently host the entire expert bank.

## Limits

Avoid increasing parallelism if small batches cannot amortize synchronization.

## Common failure modes

- A straggler rank dominates latency despite low average utilization.

## Implementation check

- Measure local and remote assignments and record maximum rank load.


## Related study

- [Run the course practicum](../../courses/sparse-model-architectures/index.md)
- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
