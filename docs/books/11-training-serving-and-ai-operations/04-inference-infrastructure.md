# 11.4 — Inference Infrastructure

<p class="study-position" data-course="11-training-serving-and-ai-operations" data-lecture="04-inference-infrastructure.md">Datasets and inference infrastructure · Lecture 4 of 6</p>

[← Dataset Engineering](03-dataset-engineering.md) · [Course outline](index.md#course-outline){ .study-overview } · [Deployment and Routing →](05-deployment-and-routing.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Model adaptation and post-training**

    - [Choosing Adaptation](01-choosing-adaptation.md)
    - [Post-Training Methods](02-post-training-methods.md)

    **Datasets and inference infrastructure**

    - [Dataset Engineering](03-dataset-engineering.md)
    - **Inference Infrastructure** (current)

    **Deployment and operations**

    - [Deployment and Routing](05-deployment-and-routing.md)
    - [LLMOps](06-llmops.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/11-training-serving-and-ai-operations.ipynb){ download } · Use the exercise under **Lecture 04**.

## Before you begin

- Courses 02, 04, and 10 or equivalent experience
- Containers and APIs
- Performance measurement

## Why this chapter exists

Connect accelerators, memory, quantization, model formats, servers, batching, streaming, caches, and speculative decoding.

## Latency belongs to the workload, not the badge

The model serves short requests quickly but slows when 30 long contract excerpts arrive together. The queue grows during peak order entry.

Separate arrival rates, input length, generation work, and wait time. Compare a small candidate with batching or input limits on a representative mix before assuming a single hardware change solves the bottleneck.

!!! note "Enduring principle"
    Inference performance is a queueing and memory problem as much as a model problem.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Incoming requests</li><li>Separate prefill and decode</li><li>Measure cache, queueing and throughput</li></ol>

## Core concepts

### GPUs

GPUs accelerate matrix operations for training and inference; memory capacity limits model size and batch. See the [GPUs concept card](../../concepts/cards/gpus.md).

**Example:** 80GB GPU runs 70B quantized; 24GB fits 7B fine-tune with QLoRA.

**Evidence of understanding:** Profile GPU utilization and memory headroom during peak inference load.

### Quantization

Quantization reduces weight precision—INT8, INT4—to cut memory and increase throughput with small quality trade-offs. See the [Quantization concept card](../../concepts/cards/quantization.md).

**Example:** AWQ 4-bit model runs 2× faster with <1 point eval drop on some tasks.

**Evidence of understanding:** Benchmark task metric and tokens/sec for FP16 versus INT4 on production hardware.

### vLLM

vLLM is a high-throughput inference server using PagedAttention for efficient KV cache memory management. See the [vLLM concept card](../../concepts/cards/vllm.md).

**Example:** vLLM serves Llama-8B at higher concurrent requests than naive HuggingFace pipeline.

**Evidence of understanding:** Load-test vLLM versus baseline server at equal hardware; report throughput and p95 latency.

### Batching

Batching groups requests to amortize GPU kernel overhead, improving throughput at possible latency cost. Continuous batching in servers interleaves sequences of different lengths. See the [Batching concept card](../../concepts/cards/batching.md).

**Example:** Batch size 32 may double throughput versus batch 1 but increase p95 latency for short prompts.

**Evidence of understanding:** Load-test at concurrency 1, 8, and 32; report throughput and p95 latency.

### Kv Cache

The KV cache stores key and value tensors for prior tokens during autoregressive decoding, avoiding recomputation of the prefix. Memory grows linearly with context length. See the [Kv Cache concept card](../../concepts/cards/kv-cache.md).

**Example:** Streaming chat reuses cached states for system prompt and prior turns, cutting latency after the first token.

**Evidence of understanding:** Compare tokens-per-second with and without KV cache on a 2k-token prefix.

## Worked example

**Situation:** Self-hosted inference must serve onboarding assistant peaks; latency spikes when concurrency jumps.

**Baseline:** Single-process model server batch size 1.

**Application:** Load-test at concurrency 1/4/8/16, measure tokens/sec and p95 latency, explore quantization trade-offs, estimate KV cache memory from context length distribution.

**Test cases:** (1) Normal: steady 4 concurrent. (2) Boundary: context exactly at cache limit. (3) Adversarial: all requests unique prefixes—cache useless.

**Measurement:** Throughput curve, p95 latency, GPU memory headroom, $/1M tokens.

**Design question:** At what concurrency does queueing dominate over compute?

## Worked walkthrough

### Measure serving under an offered workload

A toy batching formula reports a higher throughput for eight requests than for one. A user still waits while the batch forms and while earlier operations occupy the device. Measure total successful tasks per second, per-request queue time, time to first token, and time to completion at the same offered load.

Model weights use memory whether or not a particular request is running. The key–value cache grows with in-flight sequence lengths during decoding. An unrelated second prompt prevents sharing its prefix with the first, but both requests can still cache their own earlier keys and values. Weight quantization can reduce one part of memory use while leaving cache or other buffers as the bottleneck.

Record model format, device, request sizes, and concurrency before comparing runtimes. Check the short-request and long-request tails separately. If overload causes dropped requests, report them in the denominator rather than calculating latency only for the requests that finished.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
batch_sizes = [1, 4, 8]
for b in batch_sizes:
    throughput = b / (1 + 0.1 * (b - 1))
    print(f"batch={b} relative_throughput={throughput:.2f}")
```

## Engineering practice

Use the simulated batch sizes in the demonstration. Calculate relative throughput, then add a queue delay estimate and explain how you would measure real tail latency.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/11-training-serving-and-ai-operations.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 11.4](../../labs/1104-inference-infrastructure.md) for the local commands and test scaffold.

## Knowledge check

1. Throughput rises at batch eight. Does it prove individual requests finish sooner?
2. Do unrelated requests prevent a KV cache helping autoregressive decoding within each request?
3. What should a real serving test record besides throughput?

??? question "Answer guidance"
    1. No. A request may wait for batching or have a longer completion time.
    2. No. Prior keys and values are still cached within each sequence. Cross-request sharing is separate.
    3. Measure queue delay, first-token latency, total latency, and peak memory under a defined workload.

## Failure clinic

**Diagnosis exercise:** Do unrelated requests prevent a KV cache helping autoregressive decoding within each request?

??? question "Diagnosis guidance"
    No. Prior keys and values are still cached within each sequence. Cross-request sharing is separate.

## Evidence and further study

- Hu et al. — LoRA
- Ouyang et al. — InstructGPT
- Official inference-server documentation

## Continue

[← Dataset Engineering](03-dataset-engineering.md) · [Course outline](index.md#course-outline){ .study-overview } · [Deployment and Routing →](05-deployment-and-routing.md)
{: .study-directions .study-directions--footer }
