# Inference Infrastructure

**Lesson ID:** `13-model-training-04`

## Objective

Connect accelerators, memory, quantization, model formats, servers, batching, streaming, caches, and speculative decoding.

## Read

- Primary: [Inference Infrastructure](../books/11-training-serving-and-ai-operations/04-inference-infrastructure.md)

## Core concepts

- [GPUs](../concepts/cards/gpus.md)
- [quantization](../concepts/cards/quantization.md)
- [vLLM](../concepts/cards/vllm.md)

## Exercise

Use the simulated batch sizes in the demonstration. Calculate relative throughput, then add a queue delay estimate and explain how you would measure real tail latency.

## Practice

- [Run the matching lab](../labs/1104-inference-infrastructure.md).

## Check yourself

1. Throughput rises at batch eight. Does it prove individual requests finish sooner?
2. Do unrelated requests prevent a KV cache helping autoregressive decoding within each request?
3. What should a real serving test record besides throughput?

??? question "Answer guidance"
    1. No. A request may wait for batching or have a longer completion time.
    2. No. Prior keys and values are still cached within each sequence. Cross-request sharing is separate.
    3. Measure queue delay, first-token latency, total latency, and peak memory under a defined workload.
