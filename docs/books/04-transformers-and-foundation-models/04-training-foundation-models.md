# 4.4 — Training Foundation Models

<p class="study-position" data-course="04-transformers-and-foundation-models" data-lecture="04-training-foundation-models.md">Transformer blocks and training · Lecture 4 of 6</p>

[← The Transformer Block](03-the-transformer-block.md) · [Course outline](index.md#course-outline){ .study-overview } · [Inference and Sampling →](05-inference-and-sampling.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Sequence models and attention**

    - [Sequence Models Before Transformers](01-sequence-models-before-transformers.md)
    - [Attention](02-attention.md)

    **Transformer blocks and training**

    - [The Transformer Block](03-the-transformer-block.md)
    - **Training Foundation Models** (current)

    **Decoding and model selection**

    - [Inference and Sampling](05-inference-and-sampling.md)
    - [Model Families and Selection](06-model-families-and-selection.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/04-transformers-and-foundation-models.ipynb){ download } · Use the exercise under **Lecture 04**.

## Before you begin

- Courses 01–03 or equivalent experience
- Matrix multiplication intuition
- Neural-network basics

## Why this chapter exists

Study autoregressive, masked, and sequence-to-sequence objectives; data mixtures; scaling; checkpoints; and mixture-of-experts.

## Learn the task without seeing the answer key

The transcript collection contains meeting minutes and near-duplicate action-item exports. An evaluation set built from the same exports looks much cleaner than the actual meeting traffic.

Split by meeting series before creating windows, then deduplicate across splits. Keep evaluation examples from unseen teams and newer recordings. Otherwise a pretraining or fine-tuning comparison can reward memorization of workflow artifacts.

!!! note "Enduring principle"
    Pretraining compresses statistical regularities into parameters; it does not create a fact database.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Training corpus</li><li>Build prediction targets</li><li>Update model</li><li>Check clean held-out data</li></ol>

## Core concepts

### Pretraining Objectives

Pretraining objectives define self-supervised targets—causal LM, masked LM, denoising—that shape what models learn from raw text. Objective choice affects bidirectionality and use cases. See the [Pretraining Objectives concept card](../../concepts/cards/pretraining-objectives.md).

**Example:** Causal LM suits generation; masked LM suits understanding tasks before fine-tuning.

**Evidence of understanding:** Compare downstream task scores after pretraining two small models with different objectives.

### Data Mixtures

Data mixtures blend corpora—web, code, books, dialog—at tuned ratios during pretraining. Mixture proportions strongly affect capabilities and biases. See the [Data Mixtures concept card](../../concepts/cards/data-mixtures.md).

**Example:** Over-weighting code improves programming but may hurt conversational tone.

**Evidence of understanding:** Ablate one corpus slice from the mixture and measure task-specific eval deltas.

### Scaling Laws

Scaling laws relate model size, data, and compute to predictable loss improvements—guiding budget allocation. They are approximate and domain-dependent. See the [Scaling Laws concept card](../../concepts/cards/scaling-laws.md).

**Example:** Doubling parameters may yield diminishing returns if data quality does not scale similarly.

**Evidence of understanding:** Fit a loss-versus-compute curve on three model sizes and extrapolate budget for target loss.

### Checkpoints

Checkpoints persist durable agent state so interrupted runs resume without repeating side effects. See the [Checkpoints concept card](../../concepts/cards/checkpoints.md).

**Example:** After approval gate, checkpoint stores pending payment until human approves, then continues.

**Evidence of understanding:** Kill run mid-loop, restore checkpoint, verify idempotent tools are not duplicated.

### Mixture Of Experts

A sparse mixture-of-experts layer routes each token to a subset of expert feed-forward networks and combines their outputs. Resident weight memory, shared computation, and cross-device communication matter even when few experts are active. See the [Mixture Of Experts concept card](../../concepts/cards/mixture-of-experts.md).

**Example:** A layer with eight equally sized routed experts and top-2 routing uses two experts per token. A shared expert, if present, adds work for every token.

**Evidence of understanding:** Report active and resident parameters separately. Measure skew, overflow or queueing, and quality on realistic input bursts.

## Worked example

**Situation:** Leadership asks for compute and data estimates to pretrain a tiny domain language model on internal policies without mistaking pretraining for a fact database.

**Baseline:** Assume memorizing all policies guarantees correct answers at inference.

**Application:** Estimate tokens in corpus, parameters for small GPT-style model, training steps given batch and context; distinguish pretraining objective (next-token) from downstream QA needs.

**Test cases:** (1) Normal: 10M tokens, 50M params. (2) Boundary: corpus dominated by duplicated templates. (3) Adversarial: contaminated eval documents inside pretrain mix.

**Measurement:** Tokens/param ratio, estimated GPU-hours, contamination check pass rate.

**Design question:** What evidence would show the model compressed statistical patterns rather than storing retrievable policy text verbatim?

## Worked walkthrough

### Convert a corpus size into update steps

Suppose a corpus contains ten million tokens and the batch has 32 sequences of length 512. A full batch consumes 16,384 tokens, so the floor calculation is 610 full updates for one pass. A loader might also train on a partial batch, use gradient accumulation, or pack sequences with different utilization. State those choices before treating 610 as an execution estimate.

An autoregressive training example supplies a prefix and predicts the next token. Masked objectives hide parts of the input, and encoder–decoder objectives can map one sequence to another. The loss evaluates the training target. It does not test whether an answer quotes today's handbook. For changing facts, an evaluation needs a dated external source and a check of the returned claim.

Many near-duplicate examples can inflate the token count without contributing much variation in evidence. For a sparse mixture-of-experts model, distinguish the total stored weights from the subset active per token. Data mix, routing, and optimizer state also affect cost. A single token-to-parameter ratio is a description of the fixture, not a universal rule for a larger run.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
tokens, params, epochs, batch = 10_000_000, 50_000_000, 1, 32
steps = tokens // (batch * 512)
ratio = tokens / params
print({"train_steps_approx": steps, "tokens_per_param": round(ratio, 2)})
print("note: pretrain learns distributions, not a queryable policy DB")
```

## Engineering practice

Use the demo's token and batch assumptions to estimate updates for a corpus twice as large. Mark which assumptions would break if many rows were duplicated.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/04-transformers-and-foundation-models.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 4.4](../../labs/0404-training-foundation-models.md) for the local commands and test scaffold.

## Knowledge check

1. A training corpus contains ten million rows but half are duplicate templates. Which figure would you report alongside the raw count?
2. Can a training objective alone guarantee the answer cites today's policy?
3. What should a fair comparison against retrieval hold fixed?

??? question "Answer guidance"
    1. Report unique or near-duplicate statistics and how the groups were detected.
    2. No. Verify against the current authoritative source and test whether the claim is supported.
    3. Use the same dated questions, expected answers, and evaluation rules.

## Failure clinic

**Diagnosis exercise:** Can a training objective alone guarantee the answer cites today's policy?

??? question "Diagnosis guidance"
    No. Verify against the current authoritative source and test whether the claim is supported.

## Evidence and further study

- Vaswani et al. — [Attention Is All You Need](https://arxiv.org/abs/1706.03762)
- Ba, Kiros, and Hinton — [Layer Normalization](https://arxiv.org/abs/1607.06450)
- Xiong et al. — [On Layer Normalization in the Transformer Architecture](https://proceedings.mlr.press/v119/xiong20b.html)
- Devlin et al. — [BERT](https://arxiv.org/abs/1810.04805)
- Brown et al. — [Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165)

## Continue

[← The Transformer Block](03-the-transformer-block.md) · [Course outline](index.md#course-outline){ .study-overview } · [Inference and Sampling →](05-inference-and-sampling.md)
{: .study-directions .study-directions--footer }
