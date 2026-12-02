# 4.3 — The Transformer Block

<p class="study-position" data-course="04-transformers-and-foundation-models" data-lecture="03-the-transformer-block.md">Transformer blocks and training · Lecture 3 of 6</p>

[← Attention](02-attention.md) · [Course outline](index.md#course-outline){ .study-overview } · [Training Foundation Models →](04-training-foundation-models.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Sequence models and attention**

    - [Sequence Models Before Transformers](01-sequence-models-before-transformers.md)
    - [Attention](02-attention.md)

    **Transformer blocks and training**

    - **The Transformer Block** (current)
    - [Training Foundation Models](04-training-foundation-models.md)

    **Decoding and model selection**

    - [Inference and Sampling](05-inference-and-sampling.md)
    - [Model Families and Selection](06-model-families-and-selection.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/04-transformers-and-foundation-models.ipynb){ download } · Use the exercise under **Lecture 03**.

## Before you begin

- Courses 01–03 or equivalent experience
- Matrix multiplication intuition
- Neural-network basics

## Why this chapter exists

Compose multi-head attention, feed-forward layers, residual paths, normalization, positional information, and masking.

## Follow one representation through the block

Asha wants to know why replacing a name also changes the task category. The model passes contextualized representations from attention through other transformations before predicting.

Track tensor shapes and isolate one change in the input. Compare the resulting owner and category outputs. This connects the block-level mechanism to behavioral evidence without assuming any individual head is assigned a stable human-readable role.

!!! note "Enduring principle"
    Depth repeatedly mixes information and transforms representations.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Incoming hidden state</li><li>Add attention and feed-forward updates</li><li>Normalize the residual stream</li></ol>

## Core concepts

### Multi-Head Attention

Multi-head attention runs several attention operations in parallel with separate projections, letting different heads capture diverse relations. Heads are often redundant but increase capacity. See the [Multi-Head Attention concept card](../../concepts/cards/multi-head-attention.md).

**Example:** One head may track syntax; another tracks coreference in the same layer.

**Evidence of understanding:** Ablate heads individually and measure perplexity or task metric impact per head.

### Residual Connections

Residual connections add layer inputs to outputs, easing gradient flow through deep stacks. They let layers learn incremental refinements instead of full remappings. See the [Residual Connections concept card](../../concepts/cards/residual-connections.md).

**Example:** Transformer blocks compute attention(x) + x rather than attention(x) alone.

**Evidence of understanding:** Train depth-12 with and without residuals and compare convergence speed.

### Normalization

Text normalization lowercases, strips diacritics, standardizes whitespace, and canonicalizes equivalents before indexing or tokenization. Over-normalization destroys discriminative identifiers. See the [Normalization concept card](../../concepts/cards/normalization.md).

**Example:** Collapsing hyphens in SKUs merges distinct product codes; preserving case matters for camelCase APIs.

**Evidence of understanding:** Compare retrieval recall with and without aggressive normalization on identifier-heavy queries.

### Mlp Blocks

MLP blocks apply position-wise feed-forward networks after attention, adding nonlinear capacity per token. They typically expand dimension 4× then project back. See the [Mlp Blocks concept card](../../concepts/cards/mlp-blocks.md).

**Example:** FFN layers store factual associations in some interpretability studies of LMs.

**Evidence of understanding:** Measure parameter count and FLOPs share of MLP versus attention in one block.

### Position

Position information tells transformers token order since self-attention is permutation-invariant without it. Methods include sinusoidal, learned, and rotary (RoPE) encodings. See the [Position concept card](../../concepts/cards/position.md).

**Example:** Rotary embeddings encode relative position in Q/K products for long-context models.

**Evidence of understanding:** Shuffle token order without position encodings and observe catastrophic perplexity increase.

## Worked example

**Situation:** The team assembles a minimal transformer block to predict the next token in incident summaries, ensuring tensor shapes flow correctly through attention and FFN.

**Baseline:** Single attention head without residuals—training unstable on small data.

**Application:** Stack multi-head attention (2 heads), residual connections, layer norm, and two-layer FFN; verify shape (batch, seq, dim) at each sub-layer; apply causal mask for autoregressive training.

**Test cases:** (1) Normal: seq_len=8, dim=16. (2) Boundary: seq_len=1 (degenerate attention). (3) Adversarial: mask bug allowing peek at future tokens.

**Measurement:** Training loss stability with/without residuals; shape assertion pass rate in unit tests.

**Design question:** Which component—residual path or normalization—would you remove first to demonstrate training failure?

## Follow the code

Run the Python example and compare its output with your prediction.

```python
seq, dim, heads = 4, 8, 2
assert dim % heads == 0
head_dim = dim // heads
x = [[0.1 * (i+j) for j in range(dim)] for i in range(seq)]
def layer_norm(row):
    mu = sum(row) / len(row)
    var = sum((v-mu)**2 for v in row) / len(row)
    return [(v-mu)/(var+1e-5)**0.5 for v in row]
out = [layer_norm(row) for row in x]
print({"seq": seq, "dim": dim, "head_dim": head_dim, "row0_norm_mean": round(sum(out[0])/len(out[0]), 3)})
```

## Engineering practice

Sketch the sequence length and feature dimensions before and after splitting into heads. Repeat the shape calculation for width 12 and three heads.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/04-transformers-and-foundation-models.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 4.3](../../labs/0403-the-transformer-block.md) for the local commands and test scaffold.

## Knowledge check

1. A model has hidden width 8 split evenly into two attention heads. What is the width per head?
2. What would a causal mask forbid at position 2?
3. What would a residual connection preserve if its sublayer outputs all zeros?

??? question "Answer guidance"
    1. Four.
    2. Attention to later positions in that sequence.
    3. It passes the input through the residual addition. A separate normalization layer can still change that result.

## Failure clinic

**Diagnosis exercise:** What would a causal mask forbid at position 2?

??? question "Diagnosis guidance"
    Attention to later positions in that sequence.

## Evidence and further study

- Vaswani et al. — Attention Is All You Need
- Devlin et al. — BERT
- Brown et al. — Language Models are Few-Shot Learners

## Continue

[← Attention](02-attention.md) · [Course outline](index.md#course-outline){ .study-overview } · [Training Foundation Models →](04-training-foundation-models.md)
{: .study-directions .study-directions--footer }
