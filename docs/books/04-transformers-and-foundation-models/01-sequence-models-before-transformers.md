# 4.1 — Sequence Models Before Transformers

<p class="study-position" data-course="04-transformers-and-foundation-models" data-lecture="01-sequence-models-before-transformers.md">Sequence models and attention · Lecture 1 of 6</p>

[Course outline](index.md#course-outline){ .study-overview } · [Attention →](02-attention.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Sequence models and attention**

    - **Sequence Models Before Transformers** (current)
    - [Attention](02-attention.md)

    **Transformer blocks and training**

    - [The Transformer Block](03-the-transformer-block.md)
    - [Training Foundation Models](04-training-foundation-models.md)

    **Decoding and model selection**

    - [Inference and Sampling](05-inference-and-sampling.md)
    - [Model Families and Selection](06-model-families-and-selection.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/04-transformers-and-foundation-models.ipynb){ download } · Use the exercise under **Lecture 01**.

## Before you begin

- Courses 01–03 or equivalent experience
- Matrix multiplication intuition
- Neural-network basics

## Why this chapter exists

Understand n-grams, recurrent networks, LSTMs, encoder–decoder models, bottlenecks, and why long-range dependencies and serial computation were difficult.

## The person named at the end

A decision begins on page one and ownership is assigned near the end. A sequence model that compresses history into a small state has little room for intervening discussion and the original thread.

Test short and long versions of the same transcript. If attribution worsens with distance, compare with a mechanism that can directly access earlier token representations. Hold the action item and speaker constant while changing the gap.

!!! note "Enduring principle"
    Architectures evolve in response to information-flow and optimization bottlenecks.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Input sequence</li><li>Update state one step at a time</li><li>Use retained context for prediction</li></ol>

## Core concepts

### N-Grams

N-gram models predict tokens from local history of n−1 prior tokens—simple, fast, and limited to short context. They remain baselines for compression and sanity checks. See the [N-Grams concept card](../../concepts/cards/n-grams.md).

**Example:** A trigram model captures 'New York' but not dependencies spanning whole paragraphs.

**Evidence of understanding:** Compare perplexity of n-gram versus small neural LM on the same held-out corpus.

### RNNs

Recurrent neural networks process sequences step by step, maintaining hidden state across time. Serial computation limits parallel training and long-range credit assignment. See the [RNNs concept card](../../concepts/cards/rnns.md).

**Example:** Character-level RNN language models learn spelling but struggle with paragraph-level coherence.

**Evidence of understanding:** Measure training steps/sec versus transformer on the same sequence length.

### LSTMs

LSTMs add gating to RNNs to mitigate vanishing gradients and capture longer dependencies than plain RNNs. They dominated seq2seq before transformers but remain in some streaming pipelines. See the [LSTMs concept card](../../concepts/cards/lstms.md).

**Example:** LSTM encoders for time-series logs capture hourly patterns over days of context.

**Evidence of understanding:** Compare validation loss at step 10k for LSTM versus transformer on identical data.

### Seq2Seq

Sequence-to-sequence models map input sequences to output sequences via encoder–decoder architectures. They underpin translation, summarization, and tool-output generation patterns. See the [Seq2Seq concept card](../../concepts/cards/seq2seq.md).

**Example:** An encoder compresses ticket text; a decoder generates structured JSON fields.

**Evidence of understanding:** Evaluate BLEU or field-level F1 on a held-out seq2seq task with beam search.

### Bottlenecks

Information bottlenecks force compressive representations—fixed-size context vectors or limited bandwidth channels. They create trade-offs between memory and expressiveness. See the [Bottlenecks concept card](../../concepts/cards/bottlenecks.md).

**Example:** Early seq2seq used a single context vector for entire sentences, losing detail on long inputs.

**Evidence of understanding:** Compare output quality on 50-token versus 500-token inputs through a fixed bottleneck.

## Worked example

**Situation:** A team must explain why decoding settings change model output and latency. They prototype next-token prediction with n-grams before adopting transformers.

**Baseline:** Trigram model over support macros—fails when incident description exceeds three-token context.

**Application:** Train n-gram on ticket corpus, identify failure at long-range dependency ("region" ... "failover"), contrast with RNN-style hidden state carry (simulated) showing bottleneck.

**Test cases:** (1) Normal: complete trigram match in template. (2) Boundary: context exactly at n-gram window edge. (3) Adversarial: repeated padding tokens dilute probability mass.

**Measurement:** Perplexity vs context length; latency per token for serial RNN simulation vs parallel n-gram lookup.

**Design question:** At what context length does the n-gram baseline break on the book scenario, and why?

## Worked walkthrough

### Compare what two sequence models remember

Suppose two report prefixes end in region east. In one, a distant earlier sentence says the backup was turned off. In the other, it says the backup is ready. A model that only sees the final two tokens uses the same next-token distribution for both prefixes. Adding more n-gram history increases the number of histories that need counts and leaves many rare or unseen.

A recurrent model instead updates a hidden vector at each step. That vector can carry useful evidence across multiple tokens, but every update must preserve the relevant detail. An LSTM uses gates to control what information is written, retained, and exposed. The computation still progresses through the sequence one step at a time.

An encoder–decoder model separates processing the input from producing the output. When a decoder only gets a single final encoding, it must recover earlier details from that bottleneck. Attention gives the decoder access to a set of encoded positions. A useful experiment holds the local ending fixed, moves the decisive fact earlier, and checks whether each system still uses it.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
from collections import Counter
text = "region east failover region west failover"
n = 3
grams = Counter(tuple(text.split()[i:i+n]) for i in range(len(text.split())-n+1))
context = ("region", "east")
candidates = [g[-1] for g in grams if g[:2] == context]
print({"context": context, "next_token_candidates": candidates})
```

## Engineering practice

List the candidates returned from the bigram example. Construct two prefixes with the same final token but different required next tokens and show why a bigram cannot distinguish them.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/04-transformers-and-foundation-models.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 4.1](../../labs/0401-sequence-models-before-transformers.md) for the local commands and test scaffold.

## Knowledge check

1. A bigram model conditions on one previous token. Can it distinguish two different histories ending in the same token?
2. Why might a recurrent model still struggle to use a fact from much earlier in a long ticket?
3. How would you compare the models on that limitation?

??? question "Answer guidance"
    1. It assigns both histories the same next-token distribution.
    2. Its hidden state must carry that information across many updates. Early details can be lost.
    3. Evaluate on the same held-out cases where the answer depends on an early fact and control for corpus and final context.

## Failure clinic

**Diagnosis exercise:** Why might a recurrent model still struggle to use a fact from much earlier in a long ticket?

??? question "Diagnosis guidance"
    Its hidden state must carry that information across many updates. Early details can be lost.

## Evidence and further study

- Vaswani et al. — [Attention Is All You Need](https://arxiv.org/abs/1706.03762)
- Ba, Kiros, and Hinton — [Layer Normalization](https://arxiv.org/abs/1607.06450)
- Xiong et al. — [On Layer Normalization in the Transformer Architecture](https://proceedings.mlr.press/v119/xiong20b.html)
- Devlin et al. — [BERT](https://arxiv.org/abs/1810.04805)
- Brown et al. — [Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165)

## Continue

[Course outline](index.md#course-outline){ .study-overview } · [Attention →](02-attention.md)
{: .study-directions .study-directions--footer }
