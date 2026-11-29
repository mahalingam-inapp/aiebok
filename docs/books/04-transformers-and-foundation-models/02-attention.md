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

## Learning objectives

- Explain why attention matters using the chapter scenario, not abstract definitions alone.
- Trace how **queries** and **keys** interact in the book-level visual.
- Implement or design the bounded practice while holding evaluation cases fixed.
- Diagnose at least two failure modes specific to attention masks.
- Decide where this chapter's mechanism belongs in a production architecture and what evidence justifies it.

!!! note "Enduring principle"
    Attention is content-dependent routing of information.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Query and keys</li><li>Scale dot products</li><li>Apply mask and softmax</li><li>Weight the values</li></ol>

## Core concepts

The concepts form a system, not a vocabulary list. Read each section below before attempting the practice exercise.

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

**Book scenario:** A team must explain why decoding settings change model output and latency.

**Situation:** Engineers need intuition for why certain tokens in a policy snippet receive more weight when summarizing an incident tied to that policy.

**Baseline:** Uniform averaging of token vectors—ignores relevance.

**Application:** Implement scaled dot-product attention: queries from summary slot, keys/values from policy tokens, visualize weight distribution over "outage", "SLA", "escalation."

**Test cases:** (1) Normal: query token aligns with one key. (2) Boundary: all keys orthogonal—uniform weights. (3) Adversarial: one key with huge norm dominates without scaling.

**Measurement:** Entropy of attention weights; summarization ROUGE vs uniform baseline on three snippets.

**Design question:** Why divide dot products by sqrt(d_k) before softmax in production-sized models?

## Follow the code

Run this short Python demonstration of **attention**. Identify the input, the decision or calculation, and the printed result.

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

Predict the result before you run it. Change one input, then explain the resulting difference using the mechanism from the worked example.

For a longer implementation, run the [course code sample](../../code-samples/04-attention-sampling.py). The query-aligned value receives more attention, and lower temperature concentrates the sampling distribution.

## Engineering practice

**Build:** Implement scaled dot-product attention and visualize weights.

Work in three passes tailored to this chapter:

1. **Baseline:** Implement the task without queries and record quality, latency, and failure cases.
2. **Mechanism:** Add keys while keeping inputs and evaluation fixed; note what changed in intermediate state.
3. **Judgment:** Compare outcomes on normal, boundary, and adversarial cases; document when attention earns its operational cost.

Capture assumptions, test cases, results, and one architecture decision record. A successful lab explains *why* behavior changed, not merely that the program ran.

**Section checkpoint**

Trace one attention query and identify which key contributes most to the weighted result.

Compare your prediction with the chapter demonstration and explain which input changed the result. The [course notebook](../../assets/notebooks/04-transformers-and-foundation-models.ipynb){ download } contains the runnable examples and a checked experiment. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

## Spec-driven habit

Every chapter lab pairs reading with **executable acceptance**. Before implementing book 4.2 — attention:

1. Draft cases in `test_lab.py` or `specs/lab-0402.yaml`.
2. Use [Cursor Plan/Agent](https://cursor.com/) with "read spec first, then minimal diff".
3. Or use [OpenSpec](https://openspec.dev/) `/opsx:propose` so requirements live in `openspec/` next to code.

→ [Spec-driven workflow guide](../../getting-started/spec-driven-workflow.md) · [Lab 4.2](../../labs/0402-attention.md)


## Architecture lens

For a production design in **Transformers and Foundation Models**, make the following explicit for **attention**:

| Concern | Question to answer |
|---|---|
| **Ownership** | Which service owns queries versus downstream consumers of its output? |
| **Contract** | What typed inputs, outputs, errors, and version does the values boundary expose? |
| **Evidence** | Which eval slices prove attention meets requirements before and after each release? |
| **Security** | What untrusted data crosses the attention masks boundary and how is it sanitized or authorized? |
| **Operations** | What is logged at this chapter's transition, what triggers retry or rollback, and what is cached? |
| **Economics** | Which resource—tokens, retrieval calls, GPU seconds, human review—dominates cost for this mechanism? |

## Failure clinic

**Diagnosis exercise:** How would an unscaled dot product distort weights when dimension grows?

??? question "Diagnosis guidance"
    Large dimensions inflate dot products → sharp softmax → vanishing gradients for other keys.

Reproduce failures at the chapter boundary—do not debug only final output.

| Failure | Symptom | Likely cause | First response |
|---|---|---|---|
| **Baseline illusion** | The system looks fine on demo prompts but fails on the book scenario | Evaluation cases do not cover queries or keys | Add the chapter's normal, boundary, and adversarial cases before tuning |
| **Mechanism mismatch** | Adding complexity does not improve the measured outcome | attention is applied at the wrong layer or without fixing inputs | Trace the lecture’s mechanism diagram and verify the transition this chapter owns |
| **Silent degradation** | Outputs remain fluent while decisions become wrong | Failure in attention masks without observability at that boundary | Log intermediate state, version config, and compare against the baseline |
| **Operational drift** | Quality changes after deploy though prompts are unchanged | Data, permissions, or upstream queries behavior shifted | Pin versions, inspect ingestion and policy filters, re-run slice evals |

Build attention from queries, keys, values, similarity scores, normalization, and weighted aggregation. When triaging, preserve authorized, minimized evidence and the model or index version. Keep raw content inside its approved access and retention policy.

## Evolution lens

- **Yesterday:** Manual playbooks, brittle rules, or single-pass models handled parts of attention without explicit queries.
- **Today:** Engineering teams implement attention as testable components with baselines, typed boundaries, and stage-specific evaluation.
- **Tomorrow:** Better automation may reduce toil, but attention masks and governance constraints will still require explicit design.
- **What survives:** Attention is content-dependent routing of information.

## Knowledge check

1. What does attention compute that a fixed convolution cannot?
2. How would an unscaled dot product distort weights when dimension grows?
3. What baseline aggregation ignores content-dependent routing?

??? question "Answer guidance"
    Q1: Dynamic routing based on query-key compatibility. Q2: Large dimensions inflate dot products → sharp softmax → vanishing gradients for other keys. Q3: Mean pooling over token vectors.

## Mastery questions

??? tip "Model answers (proficient level)"
        1. **Explain queries without jargon and give a counterexample.**
       *Proficient answer:* in attention, queries represent what information a position seeks from other positions. Counterexample: applying it when the task is fully deterministic and cheaper to hard-code.
    2. **Compare keys with attention masks using quality, cost, latency, and risk.**
       *Proficient answer:* keys are attention projections indexed for lookup—compatible queries receive high weights; attention masks zero out disallowed positions—future tokens in decoding, padding, or cross-segment boundaries. Trade quality gains against operational and security cost on the chapter scenario.
    3. **Design a minimal experiment that tests the chapter's central claim.**
       *Proficient answer:* Fix a baseline and three cases (normal, boundary, adversarial). Add only the chapter mechanism, measure one task metric plus cost/latency, and pre-register what result would falsify the claim.
    4. **Identify which component should own validation, authorization, and observability.**
       *Proficient answer:* Validation belongs at the typed boundary after keys; authorization before any side effect or retrieval of restricted data; observability at the transition attention introduces in the mechanism diagram.
    5. **State what would remain true if today's leading libraries and vendors disappeared.**
       *Proficient answer:* Attention is content-dependent routing of information.

## Self-assessment rubric

| Level | Evidence |
|---|---|
| Not yet | Can repeat terms but cannot trace the visual or predict the sample. |
| Developing | Can explain the mechanism and complete the normal case with help. |
| Proficient | Can implement the exercise, diagnose a failure, and compare a baseline. |
| Transfer | Can defend an architecture choice in a new domain with evaluation evidence. |

## Evidence and further study

- Vaswani et al. — Attention Is All You Need
- Devlin et al. — BERT
- Brown et al. — Language Models are Few-Shot Learners

## Continue

[← Sequence Models Before Transformers](01-sequence-models-before-transformers.md) · [Course outline](index.md#course-outline){ .study-overview } · [The Transformer Block →](03-the-transformer-block.md)
{: .study-directions .study-directions--footer }
