# Model Catalog

## Core explanation

Model catalog lists approved models with risk tier, eval status, and allowed use cases for developers.

## Example

Catalog shows gpt-4o approved tier-2; llama-local approved tier-1 air-gapped only.

## Check your understanding

Reject deployment requests for models not in catalog with approved version.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Ai Gateways](../../concepts/cards/ai-gateways.md)
- [Platform Engineering](../../concepts/cards/platform-engineering.md)
- [Shared Retrieval](../../concepts/cards/shared-retrieval.md)
- [Tool Registry](../../concepts/cards/tool-registry.md)

## Related chapters

- [01 Enterprise Ai Building Blocks](../../books/12-cloud-and-enterprise-ai-architecture/01-enterprise-ai-building-blocks.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
