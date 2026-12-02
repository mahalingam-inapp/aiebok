# Ai Gateways

## Core explanation

AI gateways centralize model access with auth, rate limits, logging, routing, and policy enforcement for enterprise teams.

## Example

All Bedrock and OpenAI calls flow through gateway applying PII scrub and budget caps.

## Check your understanding

Block direct model endpoint access; verify 100% traffic appears in gateway logs.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Model Catalog](../../concepts/cards/model-catalog.md)
- [Platform Engineering](../../concepts/cards/platform-engineering.md)
- [Shared Retrieval](../../concepts/cards/shared-retrieval.md)
- [Tool Registry](../../concepts/cards/tool-registry.md)

## Related chapters

- [01 Enterprise Ai Building Blocks](../../books/12-cloud-and-enterprise-ai-architecture/01-enterprise-ai-building-blocks.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
