# Reasoning Models

## Core explanation

Reasoning models allocate extra inference compute—long chains, self-checks—for math, code, and planning tasks. They trade latency and cost for accuracy on hard problems.

## Example

A reasoning model may emit scratchpad steps before the final answer on a budget word problem.

## Check your understanding

Measure accuracy and tokens used versus a base model on a reasoning benchmark.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Instruction Tuning](../../concepts/cards/instruction-tuning.md)
- [Model Routing](../../concepts/cards/model-routing.md)
- [Multimodal Models](../../concepts/cards/multimodal-models.md)
- [Open Weights](../../concepts/cards/open-weights.md)

## Related chapters

- [06 Model Families And Selection](../../books/04-transformers-and-foundation-models/06-model-families-and-selection.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
