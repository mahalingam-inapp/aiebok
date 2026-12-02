# 4.5 — Inference and Sampling

<p class="study-position" data-course="04-transformers-and-foundation-models" data-lecture="05-inference-and-sampling.md">Decoding and model selection · Lecture 5 of 6</p>

[← Training Foundation Models](04-training-foundation-models.md) · [Course outline](index.md#course-outline){ .study-overview } · [Model Families and Selection →](06-model-families-and-selection.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Sequence models and attention**

    - [Sequence Models Before Transformers](01-sequence-models-before-transformers.md)
    - [Attention](02-attention.md)

    **Transformer blocks and training**

    - [The Transformer Block](03-the-transformer-block.md)
    - [Training Foundation Models](04-training-foundation-models.md)

    **Decoding and model selection**

    - **Inference and Sampling** (current)
    - [Model Families and Selection](06-model-families-and-selection.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/04-transformers-and-foundation-models.ipynb){ download } · Use the exercise under **Lecture 05**.

## Before you begin

- Courses 01–03 or equivalent experience
- Matrix multiplication intuition
- Neural-network basics

## Why this chapter exists

Trace logits, softmax, temperature, top-k, top-p, streaming, batching, KV cache, prefix cache, and speculative decoding.

## The selector needs repeatability

The team reruns the same transcript three times and sees two owners inferred. Asha can accept variation in notes phrasing, but an ownership field must stay grounded.

Tune output behavior by field and enforce constraints downstream. Measure owner consistency and correctness across repeated runs, rather than assuming a single low-temperature run establishes determinism or quality.

!!! note "Enduring principle"
    Generation is repeated conditional prediction shaped by decoding and system context.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Token logits</li><li>Apply decoding settings</li><li>Select next token</li><li>Stop or extend the sequence</li></ol>

## Core concepts

### Logits

Logits are raw pre-softmax scores over the vocabulary for the next token. Decoding policies—temperature, top-k—operate on logits before sampling. See the [Logits concept card](../../concepts/cards/logits.md).

**Example:** Inspecting logits reveals whether the model hesitates between two equally likely tokens.

**Evidence of understanding:** Log top-5 logits for ten prompts and verify sampling changes when temperature increases.

### Sampling

Sampling draws next tokens from the predicted distribution rather than always taking the argmax. It enables diverse outputs but introduces nondeterminism unless seeded. See the [Sampling concept card](../../concepts/cards/sampling.md).

**Example:** Creative writing uses sampling; factual extraction often uses greedy or low-temperature decoding.

**Evidence of understanding:** Generate 20 completions at temperature 0 versus 1 and measure factual consistency.

### Temperature

Divide logits by a positive temperature before softmax. A lower temperature concentrates probability on the highest logits. A higher temperature spreads it more evenly. Greedy decoding picks a maximum directly. See the [Temperature concept card](../../concepts/cards/temperature.md).

**Example:** Temperature 0.2 keeps support answers stable; 1.2 increases phrasing variety for marketing copy.

**Evidence of understanding:** Plot entropy of next-token distribution versus temperature on a fixed prompt set.

### Kv Cache

The KV cache stores key and value tensors for prior tokens during autoregressive decoding, avoiding recomputation of the prefix. Memory grows linearly with context length. See the [Kv Cache concept card](../../concepts/cards/kv-cache.md).

**Example:** Streaming chat reuses cached states for system prompt and prior turns, cutting latency after the first token.

**Evidence of understanding:** Compare tokens-per-second with and without KV cache on a 2k-token prefix.

### Batching

Batching groups requests to amortize GPU kernel overhead, improving throughput at possible latency cost. Continuous batching in servers interleaves sequences of different lengths. See the [Batching concept card](../../concepts/cards/batching.md).

**Example:** Batch size 32 may double throughput versus batch 1 but increase p95 latency for short prompts.

**Evidence of understanding:** Load-test at concurrency 1, 8, and 32; report throughput and p95 latency.

## Worked example

**Situation:** A team must explain why decoding settings change model output and latency when serving incident summaries from a local model.

**Baseline:** Greedy decoding (argmax) only—deterministic but often repetitive.

**Application:** Build sampling playground: logits → temperature-scaled softmax → top-k and top-p filters; simulate KV cache hit on repeated prefix tokens; compare tokens/sec with and without cache.

**Test cases:** (1) Normal: temperature=0.7, top_p=0.9. (2) Boundary: temperature→0 approaches greedy. (3) Adversarial: top_k=1 still stochastic if temperature high.

**Measurement:** Output diversity (distinct n-grams), latency per token, cache memory vs prefix length.

**Design question:** When does KV caching stop helping because the prefix changes every request?

## Follow the code

Run the Python example and compare its output with your prediction.

```python
import random
logits = [2.0, 1.0, 0.5, 0.1]
def sample_temp(logits, temp=1.0):
    scaled = [l/temp for l in logits]
    m = max(scaled)
    ex = [math.exp(l-m) for l in scaled]
    s = sum(ex)
    probs = [e/s for e in ex]
    r = random.random()
    c = 0
    for i, p in enumerate(probs):
        c += p
        if r <= c:
            return i, probs
    return len(probs)-1, probs
import math
idx, probs = sample_temp(logits, temp=0.8)
print({"sampled_index": idx, "probs": [round(p, 3) for p in probs]})
```

## Engineering practice

Keep logits fixed and print their probabilities at two temperatures. Compare the probabilities rather than comparing a single random draw.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/04-transformers-and-foundation-models.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 4.5](../../labs/0405-inference-and-sampling.md) for the local commands and test scaffold.

## Knowledge check

1. The logits are fixed. What happens to the leading token's probability when temperature falls?
2. What is cached during autoregressive decoding?
3. What is a deterministic token-selection baseline under fixed logits?

??? question "Answer guidance"
    1. It increases when there is a unique largest logit.
    2. Keys and values for prior tokens in the same sequence. Reusing prefixes across separate requests is an additional optimization.
    3. Greedy selection takes the maximum at each step with a defined tie-break.

## Failure clinic

**Diagnosis exercise:** What is cached during autoregressive decoding?

??? question "Diagnosis guidance"
    Keys and values for prior tokens in the same sequence. Reusing prefixes across separate requests is an additional optimization.

## Evidence and further study

- Vaswani et al. — Attention Is All You Need
- Devlin et al. — BERT
- Brown et al. — Language Models are Few-Shot Learners

## Continue

[← Training Foundation Models](04-training-foundation-models.md) · [Course outline](index.md#course-outline){ .study-overview } · [Model Families and Selection →](06-model-families-and-selection.md)
{: .study-directions .study-directions--footer }
