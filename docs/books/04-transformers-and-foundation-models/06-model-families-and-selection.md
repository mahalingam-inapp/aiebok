# 4.6 — Model Families and Selection

<p class="study-position" data-course="04-transformers-and-foundation-models" data-lecture="06-model-families-and-selection.md">Decoding and model selection · Lecture 6 of 6</p>

[← Inference and Sampling](05-inference-and-sampling.md) · [Course outline](index.md#course-outline){ .study-overview } · [Course project →](index.md#course-project)
{: .study-directions }

??? note "Jump to a lecture"

    **Sequence models and attention**

    - [Sequence Models Before Transformers](01-sequence-models-before-transformers.md)
    - [Attention](02-attention.md)

    **Transformer blocks and training**

    - [The Transformer Block](03-the-transformer-block.md)
    - [Training Foundation Models](04-training-foundation-models.md)

    **Decoding and model selection**

    - [Inference and Sampling](05-inference-and-sampling.md)
    - **Model Families and Selection** (current)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/04-transformers-and-foundation-models.ipynb){ download } · Use the exercise under **Lecture 06**.

## Before you begin

- Courses 01–03 or equivalent experience
- Matrix multiplication intuition
- Neural-network basics

## Why this chapter exists

Compare base, instruction, reasoning, code, embedding, reranking, reward, safety, speech, vision, and diffusion models.

## Choose a model with the reviewers

A hosted model wins on long transcripts. The local model matches it on ordinary meetings and can keep sensitive transcripts on the approved machine.

Route by evaluated needs and permission, then include review time and escalation rates in the model decision. A larger model has a defensible role if measured benefit exceeds latency and access costs for the actual workload.

!!! note "Enduring principle"
    Select models as replaceable components against requirements, not by reputation.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Task workload</li><li>Compare model families on paired cases</li><li>Choose within quality and cost limits</li></ol>

## Core concepts

### Instruction Tuning

Instruction tuning fine-tunes models on prompt–response pairs covering diverse tasks, improving zero-shot instruction following. It shapes helpfulness and format compliance. See the [Instruction Tuning concept card](../../concepts/cards/instruction-tuning.md).

**Example:** After instruction tuning, models follow 'respond in JSON' without task-specific fine-tuning.

**Evidence of understanding:** Compare instruction-following score on 50 held-out prompts before and after tuning.

### Reasoning Models

Reasoning models allocate extra inference compute—long chains, self-checks—for math, code, and planning tasks. They trade latency and cost for accuracy on hard problems. See the [Reasoning Models concept card](../../concepts/cards/reasoning-models.md).

**Example:** A reasoning model may emit scratchpad steps before the final answer on a budget word problem.

**Evidence of understanding:** Measure accuracy and tokens used versus a base model on a reasoning benchmark.

### Multimodal Models

Multimodal models ingest text, images, audio, or video in shared architectures for joint understanding or generation. Modality alignment and tokenization differ per input type. See the [Multimodal Models concept card](../../concepts/cards/multimodal-models.md).

**Example:** A vision-language model answers questions about chart images in earnings reports.

**Evidence of understanding:** Evaluate field extraction accuracy on 50 document images with ground-truth labels.

### Open Weights

Open-weights models publish parameters for local deployment, fine-tuning, and inspection—versus API-only access. They shift control, compliance, and operational burden to your team. See the [Open Weights concept card](../../concepts/cards/open-weights.md).

**Example:** Self-hosting Llama enables air-gapped inference but requires GPU ops and security patching.

**Evidence of understanding:** Document license terms, hardware requirements, and eval parity versus API baseline before adoption.

### Model Routing

Model routing directs requests to appropriate models by task, risk, cost, or latency policy. See the [Model Routing concept card](../../concepts/cards/model-routing.md).

**Example:** Regex on ticket category routes billing to fine-tuned small model, general to large.

**Evidence of understanding:** Log route decisions; compare blended cost and quality versus single-model baseline.

## Worked example

**Situation:** Platform team must pick among base, instruction-tuned, code, embedding, and reranker models for the policy assistant—vendor marketing overwhelms requirements.

**Baseline:** Choose the largest model name on the leaderboard regardless of task.

**Application:** Define task-specific dataset (QA, citation, routing), benchmark candidates on accuracy/latency/cost slices, document when to route simple queries to small instruct model and hard ones to reasoning model.

**Test cases:** (1) Normal: straightforward policy lookup. (2) Boundary: query needing reranker after retrieval. (3) Adversarial: benchmark prompt leaked in training data inflates scores.

**Measurement:** Task success by model tier, $/1k requests, rollback time when swapping models.

**Design question:** Which requirement would force a dedicated reranker instead of a larger generative model?

## Worked walkthrough

### Choose a model for a job with a failure condition

A support team needs three tasks: locate a policy paragraph, summarize a permitted source, and review a disputed expense. An embedding encoder can help with lookup. A small instruction model may be sufficient for the summary. The dispute still needs a decision rule, evidence, and a reviewer with authority. More reasoning tokens do not supply evidence or permission by themselves.

The routing example uses declared cost and risk. Treat those as inputs and test the quality claims separately. Freeze a request set with routine answers, unsupported questions, and at least one restricted record. Record verified successes, critical failures, cost, and tail latency on the same set. If a route fails a required data constraint or a critical case, it is ineligible even if it is cheaper.

Open weights can help with deployment control. They still require checking license, hardware, version pinning, and operational support. Set a fallback for each eligible route and replay a case where the preferred model is unavailable. The output of model selection is an operating decision with evidence, not a universal ranking.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
tasks = {"lookup": 0.95, "cite": 0.88, "route": 0.91}
models = {"small-instruct": 0.01, "large-reason": 0.08}
def route(task, risk):
    if risk == "low" and tasks[task] > 0.9:
        return "small-instruct"
    return "large-reason"
for risk in ("low", "high"):
    print({"risk": risk, "model": route("lookup", risk), "cost_per_1k": models[route("lookup", risk)]})
```

## Engineering practice

Write down the example router's costs for its low- and high-risk cases. Add a case where the cheapest option misses a required behavior and define a measurement that would establish whether it is eligible.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/04-transformers-and-foundation-models.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 4.6](../../labs/0406-model-families-and-selection.md) for the local commands and test scaffold.

## Knowledge check

1. A routing example sends the low-risk request to a cheaper model. Does the example measure its quality?
2. A feature only needs to rank the three best policy passages. Which kind of model can you try first?
3. What evidence would justify changing the router?

??? question "Answer guidance"
    1. No. Its cost table and rules illustrate the decision.
    2. A retrieval model such as an embedding encoder, with a reranker if the evaluation supports it.
    3. Compare candidate routes on the same cases, including critical errors, cost, latency, and fallback decisions.

## Failure clinic

**Diagnosis exercise:** A feature only needs to rank the three best policy passages. Which kind of model can you try first?

??? question "Diagnosis guidance"
    A retrieval model such as an embedding encoder, with a reranker if the evaluation supports it.

## Evidence and further study

- Vaswani et al. — [Attention Is All You Need](https://arxiv.org/abs/1706.03762)
- Ba, Kiros, and Hinton — [Layer Normalization](https://arxiv.org/abs/1607.06450)
- Xiong et al. — [On Layer Normalization in the Transformer Architecture](https://proceedings.mlr.press/v119/xiong20b.html)
- Devlin et al. — [BERT](https://arxiv.org/abs/1810.04805)
- Brown et al. — [Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165)

## Continue

[← Inference and Sampling](05-inference-and-sampling.md) · [Course outline](index.md#course-outline){ .study-overview } · [Course project →](index.md#course-project)
{: .study-directions .study-directions--footer }
