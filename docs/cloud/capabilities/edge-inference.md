# Edge & On-Device Inference

## Capability

Run smaller models close to users or devices.

## When to use

Use for latency-sensitive or offline scenarios.

## Provider mapping

| Provider | Typical services |
|---|---|
| AWS | SageMaker Edge, IoT Greengrass patterns |
| Azure | Azure IoT Edge, ONNX on devices |
| Google Cloud | Edge TPU / mobile deployment via TFLite |

## What to test

Compare two model formats on the same device and inputs. Record memory, latency, and task failures after the device reaches its steady operating temperature.

## Common pitfalls

Model size limits and update distribution complexity.

## Related study

- [Cloud capability map](../index.md)
- [Enterprise AI building blocks](../../books/12-cloud-and-enterprise-ai-architecture/01-enterprise-ai-building-blocks.md)
- [Identity and trust boundaries](../../books/12-cloud-and-enterprise-ai-architecture/02-identity-data-and-trust-boundaries.md)
