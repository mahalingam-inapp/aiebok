# 4.2 — Attention

<p class="study-position" data-course="04-transformers-and-foundation-models" data-lecture="02-attention.md">Sequence models and attention · Lecture 2 of 6</p>

[← Sequence Models Before Transformers](01-sequence-models-before-transformers.md) · [Course outline](index.md#course-outline){ .study-overview } · [The Transformer Block →](03-the-transformer-block.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Sequence models and attention**

    - [Sequence Models Before Transformers](01-sequence-models-before-transformers.md)
    - **Attention** (current)

    **Transformer blocks and training**

    - [The Transformer Block](03-the-transformer-block.md)
    - [Training Foundation Models](04-training-foundation-models.md)

    **Decoding and model selection**

    - [Inference and Sampling](05-inference-and-sampling.md)
    - [Model Families and Selection](06-model-families-and-selection.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/04-transformers-and-foundation-models.ipynb){ download } · Use the exercise under **Lecture 02**.

## Before you begin

- Courses 01–03 or equivalent experience
- Matrix multiplication intuition
- Neural-network basics

## Why this chapter exists

Build attention from queries, keys, values, similarity scores, normalization, and weighted aggregation.

## Attention can favor the wrong mention

The transcript mentions Jules twice in a budget discussion and once in the final ownership sentence. The extractor attaches the budget owner to the deliverable.

Attention creates input-dependent mixtures of representations. It does not guarantee the weighting reflects the role required by the task. Test with a transcript that repeats a distractor and check the observable owner assignment before using attention weights as an explanation.

!!! note "Enduring principle"
    Attention is content-dependent routing of information.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Query and keys</li><li>Scale dot products</li><li>Apply mask and softmax</li><li>Weight the values</li></ol>

## Core concepts

### Queries

In attention, queries represent what information a position seeks from other positions. They are learned projections of hidden states, not user search queries. See the [Queries concept card](../../concepts/cards/queries.md).

**Example:** Each decoder token issues a query vector to attend over encoder keys during translation.

**Evidence of understanding:** Visualize query-key dot products and verify peak weights align with alignments.

### Keys

Keys are attention projections indexed for lookup—compatible queries receive high weights. Together with values they implement content-addressable memory over sequences. See the [Keys concept card](../../concepts/cards/keys.md).

**Example:** A pronoun's query should match keys at its antecedent position for correct coreference routing.

**Evidence of understanding:** Mask illegal keys and confirm attention mass stays on permitted positions only.

### Values

Values carry the content aggregated by attention weights—what actually flows between positions. Weighted sums of values update each position's representation. See the [Values concept card](../../concepts/cards/values.md).

**Example:** Attending to a verb's value brings predicate information into the subject's representation.

**Evidence of understanding:** Compare hidden states with and without value projection on a toy attention module.

### Scaled Dot Product

Scaled dot-product attention computes softmax(QKᵀ/√d)V, scaling dot products to stable gradients. It is the core operation inside transformer blocks. See the [Scaled Dot Product concept card](../../concepts/cards/scaled-dot-product.md).

**Example:** Without scaling, large dimensions push softmax into near one-hot distributions and vanishing gradients.

**Evidence of understanding:** Implement attention and verify gradient norms remain stable with versus without √d scaling.

### Attention Masks

Attention masks zero out disallowed positions—future tokens in decoding, padding, or cross-segment boundaries. Masks enforce causality and ignore irrelevant tokens. See the [Attention Masks concept card](../../concepts/cards/attention-masks.md).

**Example:** Causal masks prevent a language model from peeking at answer tokens during training.

**Evidence of understanding:** Apply a causal mask and confirm no weight connects position i to j > i.

## Worked example

**Situation:** Three positions have values 10, 2, and 99. The first and third keys match the query, but the third position is masked.

**Baseline:** Apply softmax to all three scores. The matching key with value 99 can contribute despite the mask requirement.

**Application:** Exclude the third score from softmax. The remaining weights are approximately 0.67 and 0.33, so their weighted values contribute 6.70 and 0.66.

**Test cases:** All positions allowed, the third position masked, and a mask permitting only the second position.

**Measurement:** With the third masked, its weight must be zero and the output about 7.36. If only the second is allowed, the output is 2.

**Design question:** Why would setting the final value to zero after softmax give a different result?

<figure class="lecture-figure" markdown="1">

![The first value contributes about 6.70 and the second about 0.66. The masked value 99 contributes zero. Together, the contributions are about 7.36.](../../assets/illustrations/transformers-02.png)

<figcaption>The first value contributes about 6.70 and the second about 0.66. The masked value 99 contributes zero. Together, the contributions are about 7.36.</figcaption>
</figure>

## Worked walkthrough

### Calculate what the masked position contributes

The query matches the first and third keys. The third value is 99, enough to dominate a result if admitted. The scores for the first and second positions are 1/√2 and 0. The third position is disallowed, so compute softmax over the first two scores. The resulting weights are about 0.67 and 0.33.

The values are 10 and 2. Multiplying each value by its weight gives about 6.70 and 0.66. The weighted sum is about 7.36. Masking after softmax would already have allocated some probability to the disallowed position. Setting that position's contribution to zero without renormalizing would leave less than one unit of weight on the allowed positions.

Think of a query as a request for information, a key as what a position can match, and a value as the content the position contributes. Software must implement their tensor shapes and masks explicitly. In an autoregressive model the mask excludes future positions. A padding mask solves a different problem. A query with no permitted keys needs a defined result or a clear error.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
from math import exp, sqrt

query = (1, 0)
keys = [(1, 0), (0, 1), (1, 0)]
values = [10, 2, 99]
allowed = [True, True, False]
scores = [sum(q * k for q, k in zip(query, key)) / sqrt(len(query)) for key in keys]
largest = max(score for score, keep in zip(scores, allowed) if keep)
weights = [exp(score - largest) if keep else 0 for score, keep in zip(scores, allowed)]
weights = [weight / sum(weights) for weight in weights]
assert weights[2] == 0
print("attention output", round(sum(w * v for w, v in zip(weights, values)), 3))
```

**Read the result.** The last key would match the query but its weight is zero after masking. The value 99 makes a masking error visible in the final weighted output.

## Engineering practice

Run the attention example and compute the weighted value by hand. Change which key is masked, then record the output and the masked key's weight.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/04-transformers-and-foundation-models.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 4.2](../../labs/0402-attention.md) for the local commands and test scaffold.

## Knowledge check

1. For two values 2 and 8 with attention weights 0.25 and 0.75, what is the output?
2. What changes if the second position is masked before computing softmax?
3. Why divide dot-product logits by the square root of key dimension?

??? question "Answer guidance"
    1. 0.25 × 2 + 0.75 × 8 = 6.5.
    2. The second weight is zero and the first is one, giving 2.
    3. It counteracts the typical growth in logit scale with dimension and reduces premature concentration of the softmax.

## Failure clinic

**Diagnosis exercise:** What changes if the second position is masked before computing softmax?

??? question "Diagnosis guidance"
    The second weight is zero and the first is one, giving 2.

## Evidence and further study

- Vaswani et al. — [Attention Is All You Need](https://arxiv.org/abs/1706.03762)
- Ba, Kiros, and Hinton — [Layer Normalization](https://arxiv.org/abs/1607.06450)
- Xiong et al. — [On Layer Normalization in the Transformer Architecture](https://proceedings.mlr.press/v119/xiong20b.html)
- Devlin et al. — [BERT](https://arxiv.org/abs/1810.04805)
- Brown et al. — [Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165)

## Continue

[← Sequence Models Before Transformers](01-sequence-models-before-transformers.md) · [Course outline](index.md#course-outline){ .study-overview } · [The Transformer Block →](03-the-transformer-block.md)
{: .study-directions .study-directions--footer }
