# 2.3 — Unsupervised and Representation Learning

<p class="study-position" data-course="02-machine-learning-systems" data-lecture="03-unsupervised-and-representation-learning.md">Representations and neural networks · Lecture 3 of 6</p>

[← Supervised Learning](02-supervised-learning.md) · [Course outline](index.md#course-outline){ .study-overview } · [Neural Networks →](04-neural-networks.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Problem framing and supervised models**

    - [Problems, Data, and Baselines](01-problems-data-and-baselines.md)
    - [Supervised Learning](02-supervised-learning.md)

    **Representations and neural networks**

    - **Unsupervised and Representation Learning** (current)
    - [Neural Networks](04-neural-networks.md)

    **Evidence and lifecycle**

    - [Evaluation and Error Analysis](05-evaluation-and-error-analysis.md)
    - [The ML Lifecycle](06-the-ml-lifecycle.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/02-machine-learning-systems.ipynb){ download } · Use the exercise under **Lecture 03**.

## Before you begin

- Course 01 or equivalent experience
- Basic Python
- Graphs and averages

## Why this chapter exists

Use unlabeled data to discover structure, compress observations, and learn reusable representations.

## A cluster is a clue

An unsupervised analysis finds a tight cluster of short requests submitted in the evening. The model labels it ‘low detail’. The tenant liaison suspects these are residents using an accessibility setting on the form.

Read sampled requests before turning cluster labels into operational categories. Compare source and task variables and check stability after removing time of day. A useful cluster can describe a form problem that no repair model should learn from.

!!! note "Enduring principle"
    Structure found by an algorithm is a hypothesis to validate, not a fact.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Unlabeled examples</li><li>Build representations</li><li>Group nearby samples</li><li>Inspect group stability</li></ol>

## Core concepts

### Clustering

Clustering groups unlabeled points by similarity—k-means, hierarchical, or density methods. Clusters are hypotheses about structure that require domain validation. See the [Clustering concept card](../../concepts/cards/clustering.md).

**Example:** Grouping support tickets by embedding clusters reveals recurring themes but does not automatically name them correctly.

**Evidence of understanding:** Measure cluster stability under bootstrap resampling and have a domain expert label ten clusters for coherence.

### Dimensionality Reduction

Dimensionality reduction projects high-dimensional data to fewer dimensions for visualization, compression, or denoising—PCA, t-SNE, UMAP. Preserved geometry depends on the method. See the [Dimensionality Reduction concept card](../../concepts/cards/dimensionality-reduction.md).

**Example:** PCA on ticket embeddings for dashboard visualization may linearly mix topics; UMAP preserves local neighborhoods differently.

**Evidence of understanding:** Compare reconstruction error (PCA) or neighborhood preservation metrics on a fixed sample.

### Autoencoders

Autoencoders learn compressed representations by reconstructing inputs through a bottleneck layer. They support anomaly detection and pretraining when labels are scarce. See the [Autoencoders concept card](../../concepts/cards/autoencoders.md).

**Example:** Reconstruction error spikes on malformed log lines that never appeared in training—useful for anomaly alerts.

**Evidence of understanding:** Flag the top 1% reconstruction errors and measure precision of true anomalies among them.

### Self-Supervision

Self-supervision creates training signal from the data itself—mask prediction, contrastive pairs—without manual labels. It scales representation learning to massive unlabeled corpora. See the [Self-Supervision concept card](../../concepts/cards/self-supervision.md).

**Example:** BERT-style masked language modeling learns syntax and semantics from raw text before task fine-tuning.

**Evidence of understanding:** Pretrain on domain corpus and compare downstream task accuracy versus training from scratch.

### Representation Learning

Representation learning discovers features automatically instead of hand-engineering them. Quality of representations determines retrieval, transfer, and sample efficiency. See the [Representation Learning concept card](../../concepts/cards/representation-learning.md).

**Example:** Sentence embeddings trained on internal docs outperform bag-of-words on paraphrase-heavy policy search.

**Evidence of understanding:** Evaluate embeddings on a retrieval benchmark with paraphrases and hard negatives.

## Worked example

**Situation:** Unlabeled merchant transaction narratives pile up; compliance wants emergent fraud motifs without predefined labels.

**Baseline:** Random cluster assignment—stable clusters but meaningless.

**Application:** Embed narratives with TF–IDF, k-means with k sweep, visualize with PCA, then manually validate whether clusters align with known fraud typologies or artifacts (merchant category codes).

**Test cases:** (1) Normal: clear separation of payroll vs retail vocabularies. (2) Boundary: k equals number of MCC codes—clusters mirror metadata not text. (3) Adversarial: duplicate boilerplate terms dominating centroids.

**Measurement:** Silhouette score, cluster purity vs small labeled audit set, and analyst time to narrate cluster meaning.

**Design question:** What evidence would convince you a cluster is a fraud hypothesis rather than a preprocessing artifact?

## Worked walkthrough

### Decide whether a cluster represents work or formatting

Use two messages: salary direct deposit batch and card swipe retail purchase. The fixture turns each into a weighted term vector. No coordinate is nonzero in both, so their dot product is zero. That is a statement about the chosen representation. It does not tell a coordinator that the groups deserve different queues.

Now add a common footer, submitted through the mobile form. A term appearing in every document gets zero inverse-document-frequency weight with the particular formula log(N/df) used here. A footer that occurs only on mobile requests can still dominate if its terms are otherwise rare. Compare the clusters before and after removal while holding the underlying requests fixed. Ask a dispatcher to label a small sample independently and compare the proposed grouping with those labels.

Dimensionality reduction gives a lower-dimensional view. An autoencoder learns to compress and reconstruct inputs, and a self-supervised objective derives a training signal from the inputs themselves. Neither objective establishes that the resulting structure preserves the urgency or destination the workflow needs. Use downstream labels to test that separate claim.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
import math
docs = {"payroll": "salary direct deposit batch", "retail": "card swipe retail purchase"}
words = sorted(set(w for d in docs.values() for w in d.split()))
def vec(doc):
    counts = {w: doc.split().count(w) for w in words}
    df = {w: sum(w in d.split() for d in docs.values()) for w in words}
    n = len(docs)
    return {w: counts[w] * math.log(n / df[w]) for w in words}
va, vb = vec(docs["payroll"]), vec(docs["retail"])
dot = sum(va[w]*vb[w] for w in words)
print("payroll vs retail dot:", round(dot, 3))
```

## Engineering practice

Run the term-vector example. Add another synthetic ticket to each group and compare dot products with and without a shared boilerplate term.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/02-machine-learning-systems.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 2.3](../../labs/0203-unsupervised-and-representation-learning.md) for the local commands and test scaffold.

## Knowledge check

1. Two ticket vectors have dot product zero. What does that tell you about their coordinates?
2. All tickets from one source cluster together. How could you test whether boilerplate drove the result?
3. What would establish that a cluster is useful for routing?

??? question "Answer guidance"
    1. They are orthogonal if both are nonzero. In the bag-of-words fixture, they share no represented terms.
    2. Remove source boilerplate, keep the tickets fixed, and compare assignments.
    3. Check assignments against independently labeled destinations and compare with an existing routing rule.

## Failure clinic

**Diagnosis exercise:** All tickets from one source cluster together. How could you test whether boilerplate drove the result?

??? question "Diagnosis guidance"
    Remove source boilerplate, keep the tickets fixed, and compare assignments.

## Evidence and further study

- James et al. — [An Introduction to Statistical Learning](https://www.statlearning.com/)
- Ioffe and Szegedy — [Batch Normalization](https://arxiv.org/abs/1502.03167)
- Mitchell — Machine Learning

## Continue

[← Supervised Learning](02-supervised-learning.md) · [Course outline](index.md#course-outline){ .study-overview } · [Neural Networks →](04-neural-networks.md)
{: .study-directions .study-directions--footer }
