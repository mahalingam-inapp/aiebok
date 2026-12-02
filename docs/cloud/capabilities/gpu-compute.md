# GPU Compute for Training & Inference

## Capability

Accelerators for fine-tuning and self-hosted serving.

## When to use

Use when managed APIs are too expensive or too constrained.

## Provider mapping

| Provider | Typical services |
|---|---|
| AWS | EC2 P/G instances, SageMaker |
| Azure | Azure NC/ND series, AmlCompute |
| Google Cloud | GCE A2/L4, Vertex training clusters |

## What to test

Measure memory, utilization, and verified tasks per second at two batch sizes. Include model weights and cache in the memory calculation.

## Common pitfalls

Capacity planning, spot interruption, and idle GPU cost.

## Related study

- [Cloud capability map](../index.md)
- [Enterprise AI building blocks](../../books/12-cloud-and-enterprise-ai-architecture/01-enterprise-ai-building-blocks.md)
- [Identity and trust boundaries](../../books/12-cloud-and-enterprise-ai-architecture/02-identity-data-and-trust-boundaries.md)
