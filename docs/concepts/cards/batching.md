# Batching

## Core explanation

Batching groups requests to amortize GPU kernel overhead, improving throughput at possible latency cost. Continuous batching in servers interleaves sequences of different lengths.

## Example

Batch size 32 may double throughput versus batch 1 but increase p95 latency for short prompts.

## Check your understanding

Load-test at concurrency 1, 8, and 32; report throughput and p95 latency.

## When to use

Use when optimizing latency, cost, or throughput of generation and serving paths.

## Limits

Skip micro-optimizations before measuring end-to-end SLOs and quality slices.

## Common failure modes

- KV cache bugs causing repetition or truncation
- Sampling settings that look fluent but fail eval slices
- Batching that violates latency SLOs


## Related concepts

- [Gpus](../../concepts/cards/gpus.md)
- [Kv Cache](../../concepts/cards/kv-cache.md)
- [Logits](../../concepts/cards/logits.md)
- [Quantization](../../concepts/cards/quantization.md)

## Related chapters

- [05 Inference And Sampling](../../books/04-transformers-and-foundation-models/05-inference-and-sampling.md)
- [04 Inference Infrastructure](../../books/11-training-serving-and-ai-operations/04-inference-infrastructure.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
