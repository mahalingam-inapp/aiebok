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

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Incoming residual stream</li><li>Normalize, compute attention, and add update</li><li>Normalize, compute feed-forward update, and add again</li></ol>

## Core concepts

### Multi-Head Attention

Multi-head attention runs several attention operations in parallel with separate projections, letting different heads capture diverse relations. Multiple heads allow different weighting patterns. Which patterns are learned depends on the task and weights. See the [Multi-Head Attention concept card](../../concepts/cards/multi-head-attention.md).

**Example:** One head may track syntax; another tracks coreference in the same layer.

**Evidence of understanding:** Ablate heads individually and measure perplexity or task metric impact per head.

### Residual Connections

Residual connections add layer inputs to outputs, easing gradient flow through deep stacks. They let layers learn incremental refinements instead of full remappings. See the [Residual Connections concept card](../../concepts/cards/residual-connections.md).

**Example:** Transformer blocks compute attention(x) + x rather than attention(x) alone.

**Evidence of understanding:** Train depth-12 with and without residuals and compare convergence speed.

### Layer Normalization

Layer normalization computes the mean and variance across one example's selected feature dimensions. In a transformer it typically normalizes each token vector across its hidden width, with learned scale and offset in the full layer. See the [Layer Normalization concept card](../../concepts/cards/layer-normalization.md).

**Example:** For a width-eight residual stream, normalize eight values at each token position. No statistic combines earlier and later positions.

**Evidence of understanding:** Check that normalization preserves width and that changing a future token cannot alter the normalized features of an earlier token.

### Mlp Blocks

MLP blocks apply position-wise feed-forward networks after attention, adding nonlinear capacity per token. They typically expand dimension 4× then project back. See the [Mlp Blocks concept card](../../concepts/cards/mlp-blocks.md).

**Example:** A width-eight input can be transformed to sixteen intermediate features and projected back to eight before the residual addition.

**Evidence of understanding:** Measure parameter count and FLOPs share of MLP versus attention in one block.

### Position

Position information tells transformers token order since self-attention is permutation-invariant without it. Methods include sinusoidal, learned, and rotary (RoPE) encodings. See the [Position concept card](../../concepts/cards/position.md).

**Example:** Rotary embeddings encode relative position in Q/K products for long-context models.

**Evidence of understanding:** Shuffle token order without position encodings and observe catastrophic perplexity increase.

## Worked example

**Situation:** Four token vectors of width eight enter one causal transformer block with two heads.

**Baseline:** Replace the attention update with zero. All remaining operations are position-wise and cannot make an allowed earlier token influence a later output.

**Application:** Split queries, keys, and values across the two heads. Attend only to current and earlier tokens. Combine the heads and add the attention update, then add a position-wise feed-forward update.

**Test cases:** Preserve four rows of width eight. Change the last input row and expect earlier outputs to match. If you change the width to 12 and use three heads, expect four features per head again.

**Measurement:** Check input and output shapes and causal independence before attempting training. The fixture uses fixed weights and does not estimate prediction quality.

**Design question:** Why would normalization over the whole sequence violate the causal test even with a correct attention mask?

<figure class="lecture-figure" markdown="1">

![Four rows of width eight pass through two residual additions. Causal attention mixes current and earlier token positions. The feed-forward network changes features within each row. Both updates return to width eight.](../../assets/illustrations/transformers-03.png)

<figcaption>Four rows of width eight pass through two residual additions. Causal attention mixes current and earlier token positions. The feed-forward network changes features within each row. Both updates return to width eight.</figcaption>
</figure>

## Worked walkthrough

### Follow the residual stream through a pre-normalized block

Start with four token positions and width eight. Each position has a vector of eight activations. For two heads of width four, each Q, K, and V projection is reshaped to four positions by two heads by four values. Each head produces a four-by-four matrix of scores over positions. The causal mask prevents position 2 from seeing positions 3 and 4 when positions are counted from one.

This example uses the pre-normalized layout. Apply layer normalization to each position's eight features before attention. Concatenate the two head outputs, project back to width eight, and add that update to the original stream. Normalize the new stream before the position-wise feed-forward network and add a second width-eight update. Both skip connections require the same width on their two inputs. In the original Transformer the normalization follows each residual addition. Check which layout a checkpoint uses before comparing implementations.

The implementation below uses identity projections for attention and deterministic toy feed-forward weights. Those choices let you inspect the mechanics before learning any weights. Perturb the final token and compare the first three outputs. They stay exactly equal because the final position is outside their causal mask. Normalizing across token positions instead would leak information even if the attention mask were correct.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
from math import exp, sqrt

def layer_normalize(row):
    mean = sum(row) / len(row)
    variance = sum((value - mean) ** 2 for value in row) / len(row)
    return [(value - mean) / sqrt(variance + 1e-5) for value in row]

def add_rows(left, right):
    return [a + b for a, b in zip(left, right, strict=True)]

def causal_attention(rows, heads):
    # Use identity projections for Q, K, V and the combined output.
    width = len(rows[0])
    if heads <= 0 or width % heads:
        raise ValueError("width must be divisible by a positive head count")
    depth = width // heads
    updates = []
    for i, row in enumerate(rows):
        merged = []
        for head in range(heads):
            start = head * depth
            stop = start + depth
            query = row[start:stop]
            visible = [key[start:stop] for key in rows[:i + 1]]
            scores = [sum(q * k for q, k in zip(query, key)) / sqrt(depth)
                      for key in visible]
            peak = max(scores)
            weights = [exp(score - peak) for score in scores]
            total = sum(weights)
            merged.extend(sum(w * value for w, value in zip(weights, column)) / total
                          for column in zip(*visible))
        updates.append(merged)
    return updates

def feed_forward(row):
    # Fixed position-wise weights expand width d to 2d, then project to d.
    positive = [max(0, value) for value in row]
    negative = [max(0, -value) for value in row]
    return [0.5 * a + 0.25 * b for a, b in zip(positive, negative)]

def block(rows, heads):
    normalized = [layer_normalize(row) for row in rows]
    attention = causal_attention(normalized, heads)
    stream = [add_rows(row, update) for row, update in zip(rows, attention)]
    return [add_rows(row, feed_forward(layer_normalize(row))) for row in stream]

length, width, heads = 4, 8, 2
inputs = [[(position + 1) * (feature + 1) / 10 for feature in range(width)]
          for position in range(length)]
output = block(inputs, heads)
changed_last = [*inputs[:-1], inputs[-1][::-1]]
assert len(output) == length and all(len(row) == width for row in output)
assert output != inputs
assert block(changed_last, heads)[:-1] == output[:-1]
assert block(changed_last, heads)[-1] != output[-1]
print(f"Input/output: {length} × {width}; each head: {length} × {width // heads}")
print("Earlier positions match after changing the last token.")
```

**Read the result.** The block preserves shape. Changing the final row changes its own output while every earlier row remains equal. The example omits learned projections and trains no weights.

## Engineering practice

Trace the input, per-head scores, and both residual shapes. Repeat with width 12 and three heads, then confirm that changing the last token still leaves earlier outputs unchanged.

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

- Vaswani et al. — [Attention Is All You Need](https://arxiv.org/abs/1706.03762)
- Ba, Kiros, and Hinton — [Layer Normalization](https://arxiv.org/abs/1607.06450)
- Xiong et al. — [On Layer Normalization in the Transformer Architecture](https://proceedings.mlr.press/v119/xiong20b.html)
- Devlin et al. — [BERT](https://arxiv.org/abs/1810.04805)
- Brown et al. — [Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165)

## Continue

[← Attention](02-attention.md) · [Course outline](index.md#course-outline){ .study-overview } · [Training Foundation Models →](04-training-foundation-models.md)
{: .study-directions .study-directions--footer }
