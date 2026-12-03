# 13.5 — Long Context, World Models, and Continual Learning

<p class="study-position" data-course="13-multimodal-and-frontier-systems" data-lecture="05-long-context-world-models-and-continual-learning.md">Emerging systems and evidence · Lecture 5 of 6</p>

[← Computer Use and Embodied Action](04-computer-use-and-embodied-action.md) · [Course outline](index.md#course-outline){ .study-overview } · [How to Track the Frontier →](06-how-to-track-the-frontier.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Documents, vision, and audio**

    - [Vision and Document Intelligence](01-vision-and-document-intelligence.md)
    - [Speech and Audio](02-speech-and-audio.md)

    **Generative media and bounded action**

    - [Image and Video Generation](03-image-and-video-generation.md)
    - [Computer Use and Embodied Action](04-computer-use-and-embodied-action.md)

    **Emerging systems and evidence**

    - **Long Context, World Models, and Continual Learning** (current)
    - [How to Track the Frontier](06-how-to-track-the-frontier.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/13-multimodal-and-frontier-systems.ipynb){ download } · Use the exercise under **Lecture 05**.

## Before you begin

- Courses 03–12 as relevant, or equivalent experience
- Evidence-oriented research reading
- Risk awareness

## Why this chapter exists

Examine active directions without mistaking larger demonstrations for solved engineering problems.

## A longer context window can hide missing retrieval

A model receives a long transcript but overlooks a brief correction two-thirds of the way through. Flipping to a bigger context window raises cost without fixing the omission.

Place a known correction at different positions and measure whether the answer uses it. Compare targeted retrieval with the longer window using the same corrections and authority decisions.

!!! note "Enduring principle"
    Frontier techniques should be decomposed into representation, memory, search, learning, and control claims.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>History or environment state</li><li>Estimate a next state</li><li>Test recall, prediction or retention</li></ol>

## Core concepts

### Long Context

Long context models attend to hundred-thousand-plus tokens in one window—reducing need for retrieval but not eliminating cost or lost-in-middle effects. See the [Long Context concept card](../../concepts/cards/long-context.md).

**Example:** Pasting entire contract for QA works until cost and middle-section attention degrade answers.

**Evidence of understanding:** Compare long-context versus RAG on 50 questions requiring distant clause lookup.

### World Models

World models learn predictive representations of environments for planning or simulation—active research area with engineering gaps. See the [World Models concept card](../../concepts/cards/world-models.md).

**Example:** Game agent predicts next frame state to plan moves without full environment queries.

**Evidence of understanding:** Benchmark predicted versus actual state error on controlled simulation suite.

### Continual Learning

Continual learning updates models on new data without catastrophic forgetting of prior tasks. Production systems often prefer explicit versioning and retraining over true continual learning today. See the [Continual Learning concept card](../../concepts/cards/continual-learning.md).

**Example:** Adding new product SKUs to classifier without retraining on old SKUs should not collapse accuracy on legacy labels.

**Evidence of understanding:** Measure accuracy on old and new task slices after incremental update versus full retrain baseline.

### Memory

Memory in frontier systems spans working, episodic, and semantic stores beyond context windows—implementation varies widely. See the [Memory concept card](../../concepts/cards/memory.md).

**Example:** Agent stores user preferences in durable memory retrieved each session.

**Evidence of understanding:** Test memory CRUD and measure retrieval precision on continuation tasks.

### Test-Time Adaptation

Test-time adaptation updates model behavior during inference from recent inputs—risky for stability without guardrails. See the [Test-Time Adaptation concept card](../../concepts/cards/test-time-adaptation.md).

**Example:** Adapter adjusts to user's jargon mid-session if enabled with rollback.

**Evidence of understanding:** Compare adaptation on versus off for target slice with regression suite unchanged.

## Worked example

**Situation:** Vendor claims 1M-token context replaces retrieval for policy assistant; architect must evaluate against strong baselines.

**Baseline:** Accept vendor demo as proof—no controlled comparison.

**Application:** Decompose claim into representation, memory, search, learning components; compare long-context vs RAG vs explicit state on cost, accuracy, freshness for policy QA slice.

**Test cases:** (1) Normal: answer in first 10k tokens. (2) Boundary: needle buried at 800k. (3) Adversarial: policy updated after context cached.

**Measurement:** Accuracy vs position, cost per query, freshness lag on updated clause.

**Design question:** Which failure mode proves long context did not solve retrieval?

## Worked walkthrough

### Compare long context, retrieval, and durable state on one request

Suppose a policy assistant needs to resume a decision after a restart. Long context is a large working input. Retrieval selects evidence from a changing collection. Durable state records what was already decided and which effects occurred. A design can use all three, but each solves a different information problem.

The fixture lists sample quality and cost estimates for these choices. A meaningful comparison should use the same authorized source revisions, prompts, workload, and outcome test. A model that accepts a large context may still have trouble using a critical detail buried in the middle. Test evidence at several locations in the input.

A world model predicts how a state changes, possibly in response to actions. Continual learning updates model behavior over time and must be checked for regressions on old tasks. A restart problem can often be solved by persisting inspectable state without changing model weights. Start with the experiment that distinguishes the real requirement.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
methods = {"long_context": 0.88, "rag": 0.91, "explicit_state": 0.89}
cost = {"long_context": 9, "rag": 3, "explicit_state": 2}
print({m: {"acc": methods[m], "cost": cost[m]} for m in methods})
```

## Engineering practice

Compare the workbook's fixture options on the same request. Add a restart requirement and identify which option exposes saved state for inspection.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/13-multimodal-and-frontier-systems.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 13.5](../../labs/1305-long-context-world-models-and-continual-lea.md) for the local commands and test scaffold.

## Knowledge check

1. The fixture assigns retrieval quality 0.91 and long context 0.88. Does this establish which wins in production?
2. Which workload might need explicit persistent state?
3. What must a fresh-policy comparison hold fixed?

??? question "Answer guidance"
    1. No. The numbers illustrate trade-offs and need measurement on the intended workload.
    2. Use persistent state for a workflow that must resume or inspect prior decisions across sessions.
    3. Use the same authorized source revisions and requests, and compare accuracy, latency, and cost.

## Failure clinic

**Diagnosis exercise:** Which workload might need explicit persistent state?

??? question "Diagnosis guidance"
    Use persistent state for a workflow that must resume or inspect prior decisions across sessions.

## Evidence and further study

- Primary papers for the selected modality or frontier claim
- Model and dataset cards for every reproduced system

## Continue

[← Computer Use and Embodied Action](04-computer-use-and-embodied-action.md) · [Course outline](index.md#course-outline){ .study-overview } · [How to Track the Frontier →](06-how-to-track-the-frontier.md)
{: .study-directions .study-directions--footer }
