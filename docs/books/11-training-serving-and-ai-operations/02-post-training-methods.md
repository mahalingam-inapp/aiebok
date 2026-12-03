# 11.2 — Post-Training Methods

<p class="study-position" data-course="11-training-serving-and-ai-operations" data-lecture="02-post-training-methods.md">Model adaptation and post-training · Lecture 2 of 6</p>

[← Choosing Adaptation](01-choosing-adaptation.md) · [Course outline](index.md#course-outline){ .study-overview } · [Dataset Engineering →](03-dataset-engineering.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Model adaptation and post-training**

    - [Choosing Adaptation](01-choosing-adaptation.md)
    - **Post-Training Methods** (current)

    **Datasets and inference infrastructure**

    - [Dataset Engineering](03-dataset-engineering.md)
    - [Inference Infrastructure](04-inference-infrastructure.md)

    **Deployment and operations**

    - [Deployment and Routing](05-deployment-and-routing.md)
    - [LLMOps](06-llmops.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/11-training-serving-and-ai-operations.ipynb){ download } · Use the exercise under **Lecture 02**.

## Before you begin

- Courses 02, 04, and 10 or equivalent experience
- Containers and APIs
- Performance measurement

## Why this chapter exists

Understand supervised fine-tuning, LoRA, QLoRA, preference data, RLHF, DPO, distillation, and model merging.

## Adapting the model can improve the wrong thing

A tuned version matches the training examples more closely. Reviewers notice it now sounds certain when an approval is missing.

Hold out realistic new requests and include abstentions in the behavioral criteria. Compare the base and adapted versions on formatting and uncertainty independently before interpreting a loss improvement.

!!! note "Enduring principle"
    Adaptation trades generality and operational simplicity for targeted behavior.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Base model and behavior data</li><li>Optimize an adaptation objective</li><li>Check held-out regressions</li></ol>

## Core concepts

### SFT

Supervised fine-tuning trains on input–output pairs to imitate desired behaviors on similar tasks. See the [SFT concept card](../../concepts/cards/sft.md).

**Example:** SFT on 5k support replies teaches consistent empathy and escalation triggers.

**Evidence of understanding:** Compare SFT model to base plus prompt on held-out behavioral eval.

### LoRA

LoRA fine-tunes low-rank adapter matrices in attention layers, reducing trainable parameters versus full fine-tuning. See the [LoRA concept card](../../concepts/cards/lora.md).

**Example:** 7B model with LoRA learns domain tone on one GPU while base weights stay frozen.

**Evidence of understanding:** Report eval uplift, training cost, and adapter version at inference.

### QLoRA

QLoRA combines quantization of base weights with LoRA adapters for fine-tuning on consumer GPUs. See the [QLoRA concept card](../../concepts/cards/qlora.md).

**Example:** Fine-tune 13B on single 24GB card using 4-bit base plus LoRA adapters.

**Evidence of understanding:** Document quantization config and compare quality versus full-precision LoRA baseline.

### DPO

Direct Preference Optimization aligns models from pairwise preferences without explicit reward model training. See the [DPO concept card](../../concepts/cards/dpo.md).

**Example:** Prefer concise accurate answers over verbose wrong ones via DPO preference pairs.

**Evidence of understanding:** Win-rate versus base model on preference eval set ≥ target before deploy.

### Distillation

Distillation trains smaller student models to mimic larger teachers, trading capability for cost and speed. See the [Distillation concept card](../../concepts/cards/distillation.md).

**Example:** Student classifier matches teacher on 95% of eval at 5× lower latency.

**Evidence of understanding:** Measure student versus teacher gap on full eval and acceptable degradation threshold.

## Worked example

**Situation:** Support assistant needs tighter adherence to escalation phrasing; base instruct model drifts on edge cases.

**Baseline:** Longer prompts only—context cost rises, drift remains.

**Application:** LoRA fine-tune on curated escalation dialogs, compare SFT vs DPO if preference data exists, evaluate held-out behavioral cases, document merge/deploy plan.

**Test cases:** (1) Normal: standard escalation wording. (2) Boundary: rare dual-escalation case. (3) Adversarial: overfitting to training templates hurts novel incidents.

**Measurement:** Behavioral eval pass rate, general capability regression suite, training GPU cost.

**Design question:** How much general capability regression is acceptable for a 5-point slice gain?

## Worked walkthrough

### Choose a training signal that matches the available evidence

For the same request, a high-quality reference answer can supervise a model directly. A preferred and rejected answer form a different signal. The pair states a relative judgment, which is useful when multiple outputs can be valid but one better follows a requirement. Record why the preferred response wins and use the same input for both alternatives.

A LoRA adapter learns a low-rank weight update while the base weights remain frozen. QLoRA also uses a quantized base during training to reduce memory. These techniques affect what is stored and trained. They do not determine whether the source data gives the right signal. Compare the configured base, prompt baseline, and adaptation on the same held-out inputs.

The lecture's method scores are illustrative. A practitioner should measure task quality, a capability outside the adaptation target, and deployment constraints. If the candidate is better only on examples very close to training, collect fresh evaluation cases before choosing it.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
methods = {"prompt": 0.82, "SFT": 0.91, "DPO": 0.93}
cost = {"prompt": 1, "SFT": 4, "DPO": 6}
target = 0.90
choice = min((m for m, s in methods.items() if s >= target), key=lambda m: cost[m])
print({"method": choice, "score": methods[choice]})
```

## Engineering practice

Create one example reference answer and one preferred/rejected pair for the same synthetic request. Explain which method would use each and define a held-out regression case.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/11-training-serving-and-ai-operations.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

### Train a rank-one adapter and evaluate held-out inputs

A frozen two-output model returns the input vector. Fit two small vectors so their outer product adds a rank-one correction. Compare base and adapted error on held-out inputs, then reduce the training steps and rerun. This exercise uses a tiny linear model to make the update visible. A transformer has many more weights and training choices.

```python
training = [(1.0, 0.0), (0.0, 1.0), (-1.0, -1.0), (2.0, 1.0)]
holdout = [(2.0, -1.0), (-2.0, 3.0)]


def target(point):
    x, y = point
    signal = 2 * x - y
    return [x + signal, y - 0.5 * signal]


def base(point):
    return list(point)


a = [0.1, -0.1]
b = [0.0, 0.0]


def adapted(point):
    hidden = sum(weight * value for weight, value in zip(a, point))
    return [value + weight * hidden for value, weight in zip(base(point), b)]


for _ in range(200):
    for point in training:
        residual = [prediction - wanted for prediction, wanted in zip(adapted(point), target(point))]
        hidden = sum(weight * value for weight, value in zip(a, point))
        gradient_hidden = sum(error * weight for error, weight in zip(residual, b))
        a = [weight - 0.04 * gradient_hidden * value for weight, value in zip(a, point)]
        b = [weight - 0.04 * error * hidden for weight, error in zip(b, residual)]


def squared_error(predict):
    return sum(
        (observed - expected) ** 2
        for point in holdout
        for observed, expected in zip(predict(point), target(point))
    )


base_error = squared_error(base)
adapted_error = squared_error(adapted)
print(f"Held-out squared error: base={base_error:.3f}, adapted={adapted_error:.3f}")
assert adapted_error < 0.1 * base_error
```

[Open lab 11.2](../../labs/1102-post-training-methods.md) for the local commands and test scaffold.

## Knowledge check

1. You have correct reference responses for many requests. Which training signal can use them directly?
2. What extra data does preference training need?
3. What should be checked before deploying either adapted model?

??? question "Answer guidance"
    1. Supervised fine-tuning.
    2. Pairs or rankings with documented preferences for the same input.
    3. Evaluate the same held-out target tasks and unrelated capabilities for regression.

## Failure clinic

**Diagnosis exercise:** What extra data does preference training need?

??? question "Diagnosis guidance"
    Pairs or rankings with documented preferences for the same input.

## Evidence and further study

- Hu et al. — LoRA
- Ouyang et al. — InstructGPT
- Official inference-server documentation

## Continue

[← Choosing Adaptation](01-choosing-adaptation.md) · [Course outline](index.md#course-outline){ .study-overview } · [Dataset Engineering →](03-dataset-engineering.md)
{: .study-directions .study-directions--footer }
