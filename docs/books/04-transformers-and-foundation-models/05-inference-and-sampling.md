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

**Situation:** The next-token logits are fixed at 2.0, 1.0, 0.5, and 0.1.

**Baseline:** Use the largest logit as a deterministic choice.

**Application:** Compare softmax probabilities at temperatures 0.5 and 2.0. The colder distribution allocates more probability to the first token.

**Test cases:** Use a unique largest logit and a second example with equal logits. Reject a temperature of zero rather than dividing by it.

**Measurement:** Compare full distributions before sampling. For equal logits, both temperatures produce the same uniform distribution.

**Design question:** Why can a single observed token be the same at both temperatures even when the distributions differ?

## Worked walkthrough

### Explain one generation step before optimizing it

Take one vector of next-token logits. Softmax converts them into probabilities, and dividing by a positive temperature changes how concentrated those probabilities are. Compare them at 0.5 and 2.0 without drawing a token. The leading token should have higher probability at the colder setting because its lead over the runner-up is amplified.

Autoregressive decoding samples or selects a token, appends it, and performs the next prediction. Prefill processes the starting prompt. At later steps the key–value cache preserves earlier K and V tensors in the same sequence, so the model need not recompute those tensors for the full prefix. The current query still attends to permitted earlier positions, so the context continues to affect work and memory.

When evaluating serving changes, measure time to first token, time between tokens, and time to completion separately. Batching can raise throughput while some requests wait longer. Keep prompts and output lengths fixed across comparisons, and evaluate task correctness as well as decoding speed.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
from math import exp, isfinite
from random import Random

def probabilities(logits, temperature):
    if temperature <= 0 or not isfinite(temperature):
        raise ValueError("temperature must be finite and positive")
    largest = max(logits)
    weights = [exp((value - largest) / temperature) for value in logits]
    total = sum(weights)
    return [weight / total for weight in weights]

logits = [2.0, 1.0, 0.5, 0.1]
cold = probabilities(logits, 0.5)
warm = probabilities(logits, 2.0)
assert cold[0] > warm[0]
assert abs(sum(warm) - 1) < 1e-12
assert probabilities([1.0, 1.0], 0.5) == probabilities([1.0, 1.0], 2.0)
print("Cold:", [round(p, 3) for p in cold])
print("Warm:", [round(p, 3) for p in warm])
print("One reproducible warm draw:", Random(7).choices(range(len(logits)), weights=warm)[0])
```

**Read the result.** Temperature changes probabilities before drawing a token. Equal logits remain equal after applying any positive temperature.

## Engineering practice

Keep logits fixed and compare probabilities at temperatures 0.5 and 2.0. Then try equal logits and predict whether temperature will change the probabilities.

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

- Vaswani et al. — [Attention Is All You Need](https://arxiv.org/abs/1706.03762)
- Ba, Kiros, and Hinton — [Layer Normalization](https://arxiv.org/abs/1607.06450)
- Xiong et al. — [On Layer Normalization in the Transformer Architecture](https://proceedings.mlr.press/v119/xiong20b.html)
- Devlin et al. — [BERT](https://arxiv.org/abs/1810.04805)
- Brown et al. — [Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165)

## Continue

[← Training Foundation Models](04-training-foundation-models.md) · [Course outline](index.md#course-outline){ .study-overview } · [Model Families and Selection →](06-model-families-and-selection.md)
{: .study-directions .study-directions--footer }
