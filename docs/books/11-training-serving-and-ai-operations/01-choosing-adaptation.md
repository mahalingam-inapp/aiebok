# 11.1 — Choosing Adaptation

<p class="study-position" data-course="11-training-serving-and-ai-operations" data-lecture="01-choosing-adaptation.md">Model adaptation and post-training · Lecture 1 of 6</p>

[Course outline](index.md#course-outline){ .study-overview } · [Post-Training Methods →](02-post-training-methods.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Model adaptation and post-training**

    - **Choosing Adaptation** (current)
    - [Post-Training Methods](02-post-training-methods.md)

    **Datasets and inference infrastructure**

    - [Dataset Engineering](03-dataset-engineering.md)
    - [Inference Infrastructure](04-inference-infrastructure.md)

    **Deployment and operations**

    - [Deployment and Routing](05-deployment-and-routing.md)
    - [LLMOps](06-llmops.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/11-training-serving-and-ai-operations.ipynb){ download } · Use the exercise under **Lecture 01**.

## Before you begin

- Courses 02, 04, and 10 or equivalent experience
- Containers and APIs
- Performance measurement

## Why this chapter exists

Diagnose whether a requirement needs prompting, retrieval, tools, fine-tuning, continued pretraining, or a different model.

## Separate changing facts from persistent behavior

The assistant skips a required approval field and also gives an outdated contract amount.

A structured constraint or adaptation can improve the recurring format. The current amount belongs in versioned retrieval. Test the two behaviors separately to avoid paying to retrain the model whenever a contract changes.

!!! note "Enduring principle"
    Choose the smallest intervention at the correct system layer.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Current task-quality gap</li><li>Compare prompting, retrieval and tuning</li><li>Choose the measurable change</li></ol>

## Core concepts

### Behavior Versus Knowledge

Behavior changes how the model acts—tone, format, policy—while knowledge is factual content. RAG adds knowledge; fine-tuning often shifts behavior. See the [Behavior Versus Knowledge concept card](../../concepts/cards/behavior-versus-knowledge.md).

**Example:** Model knows refunds exist but needs SFT to always ask order ID first—that is behavior.

**Evidence of understanding:** Classify ten requirements as behavior or knowledge and map to prompt, RAG, or fine-tune.

### Prompting

Prompting steers model behavior at inference via instructions and examples without weight updates. It is the fastest iteration path when context fits. See the [Prompting concept card](../../concepts/cards/prompting.md).

**Example:** Adding 'cite sources' instruction improves citation rate without retraining.

**Evidence of understanding:** Compare prompt variants on behavioral eval with fixed model weights.

### RAG

Retrieval-augmented generation retrieves external evidence at query time and conditions generation on it. See the [RAG concept card](../../concepts/cards/rag.md).

**Example:** HR assistant retrieves current travel policy and refuses when no supporting document exists.

**Evidence of understanding:** Evaluate retrieval recall and answer faithfulness separately before end-to-end judgment.

### Fine-Tuning

Fine-tuning adapts pretrained weights with supervised or preference data when prompts and RAG cannot stabilize behavior. It trades generality and ops simplicity for targeted changes. See the [Fine-Tuning concept card](../../concepts/cards/fine-tuning.md).

**Example:** Support tone and escalation policy may need SFT when prompts drift across thousands of ticket types.

**Evidence of understanding:** Compare fine-tuned and prompt-only models on held-out behavioral eval with rollback plan.

### Model Selection

Model selection matches capabilities, cost, latency, license, and risk to task requirements—not brand prestige. See the [Model Selection concept card](../../concepts/cards/model-selection.md).

**Example:** Small model handles classification; large model only for complex reasoning slice.

**Evidence of understanding:** Benchmark three candidates on task eval with cost and latency columns in ADR.

## Worked example

**Situation:** A service must route requests across models while controlling cost and retaining rollback. Team debates prompt vs RAG vs fine-tune for tone compliance.

**Baseline:** Fine-tune immediately for every behavioral tweak.

**Application:** Decision table for ten scenarios separating knowledge gaps (RAG), style/behavior (prompt/fine-tune), tool needs, latency budgets; pick smallest intervention at correct layer.

**Test cases:** (1) Normal: update policy answer via retrieval. (2) Boundary: consistent refusal tone. (3) Adversarial: fine-tune on contaminated eval examples.

**Measurement:** Task success per intervention, operational cost, rollback complexity score.

**Design question:** Which scenario incorrectly defaults to fine-tuning when retrieval would suffice?

## Worked walkthrough

### Identify what has to change before choosing adaptation

An assistant gives an old expense deadline, produces inconsistent JSON, and cannot state today's inventory count. Each symptom suggests a different intervention. For the first, retrieve the current policy and verify its citation. For format, begin with an explicit output contract and validation. For inventory, use an authorized connection to the system of record.

If format still fails after the prompt and validation are established, collect examples of the desired behavior and weigh supervised adaptation against changing models. Keep cases for behavior you already rely on. The improvement must show up on examples the training step did not see, and the remaining failure needs a controlled fallback.

Create an experiment record with the hypothesized failure, proposed intervention, outcome metric, and a smaller baseline. An adapter can improve style or task performance. It cannot replace a current source or a permissions boundary.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
scenarios = [
    ("new policy fact", "RAG"),
    ("consistent tone", "prompt/SFT"),
    ("live database count", "tool"),
]
for need, fix in scenarios:
    print({"need": need, "intervention": fix})
```

## Engineering practice

Classify a stale policy fact, inconsistent JSON format, and a current inventory count. Pick the smallest intervention and define how to test each result.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/11-training-serving-and-ai-operations.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 11.1](../../labs/1101-choosing-adaptation.md) for the local commands and test scaffold.

## Knowledge check

1. A policy changes weekly and responses must cite it. Which intervention should you try first?
2. When is a prompt-only baseline appropriate?
3. What evidence would justify trying supervised fine-tuning?

??? question "Answer guidance"
    1. Use authorized retrieval against the current policy and verify citations.
    2. When the facts are already available and the issue is response format, style, or task interpretation.
    3. A repeatable held-out behavior gap after prompting, plus adequate examples and a regression suite.

## Failure clinic

**Diagnosis exercise:** When is a prompt-only baseline appropriate?

??? question "Diagnosis guidance"
    When the facts are already available and the issue is response format, style, or task interpretation.

## Evidence and further study

- Hu et al. — LoRA
- Ouyang et al. — InstructGPT
- Official inference-server documentation

## Continue

[Course outline](index.md#course-outline){ .study-overview } · [Post-Training Methods →](02-post-training-methods.md)
{: .study-directions .study-directions--footer }
