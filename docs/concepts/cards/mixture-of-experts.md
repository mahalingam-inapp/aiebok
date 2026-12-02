# Mixture Of Experts

## Core explanation

A sparse mixture-of-experts layer routes each token to a subset of expert feed-forward networks and combines their outputs. Resident weight memory, shared computation, and cross-device communication matter even when few experts are active.

## Example

A layer with eight equally sized routed experts and top-2 routing uses two experts per token. A shared expert, if present, adds work for every token.

## Check your understanding

Report active and resident parameters separately. Measure skew, overflow or queueing, and quality on realistic input bursts.

## When to use

Use when a larger parameter budget is plausible at bounded token compute.

## Limits

Favor a dense baseline for workloads that cannot accommodate resident experts or inter-device traffic.

## Common failure modes

- A router concentrates a burst on a few experts.

## Implementation check

- Count active and resident weights, including shared layers.


## Related concepts

- [Checkpoints](../../concepts/cards/checkpoints.md)
- [Data Mixtures](../../concepts/cards/data-mixtures.md)
- [Pretraining Objectives](../../concepts/cards/pretraining-objectives.md)
- [Scaling Laws](../../concepts/cards/scaling-laws.md)

## Related chapters

- [04 Training Foundation Models](../../books/04-transformers-and-foundation-models/04-training-foundation-models.md)

## Related study

- [Run the course practicum](../../courses/sparse-model-architectures/index.md)
- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
