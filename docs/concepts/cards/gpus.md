# Gpus

## Core explanation

GPUs accelerate matrix operations for training and inference; memory capacity limits model size and batch.

## Example

80GB GPU runs 70B quantized; 24GB fits 7B fine-tune with QLoRA.

## Check your understanding

Profile GPU utilization and memory headroom during peak inference load.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Batching](../../concepts/cards/batching.md)
- [Kv Cache](../../concepts/cards/kv-cache.md)
- [Quantization](../../concepts/cards/quantization.md)
- [Vllm](../../concepts/cards/vllm.md)

## Related chapters

- [04 Inference Infrastructure](../../books/11-training-serving-and-ai-operations/04-inference-infrastructure.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
