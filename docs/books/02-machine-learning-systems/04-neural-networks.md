# 2.4 — Neural Networks

<p class="study-position" data-course="02-machine-learning-systems" data-lecture="04-neural-networks.md">Representations and neural networks · Lecture 4 of 6</p>

[← Unsupervised and Representation Learning](03-unsupervised-and-representation-learning.md) · [Course outline](index.md#course-outline){ .study-overview } · [Evaluation and Error Analysis →](05-evaluation-and-error-analysis.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Problem framing and supervised models**

    - [Problems, Data, and Baselines](01-problems-data-and-baselines.md)
    - [Supervised Learning](02-supervised-learning.md)

    **Representations and neural networks**

    - [Unsupervised and Representation Learning](03-unsupervised-and-representation-learning.md)
    - **Neural Networks** (current)

    **Evidence and lifecycle**

    - [Evaluation and Error Analysis](05-evaluation-and-error-analysis.md)
    - [The ML Lifecycle](06-the-ml-lifecycle.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/02-machine-learning-systems.ipynb){ download } · Use the exercise under **Lecture 04**.

## Before you begin

- Course 01 or equivalent experience
- Basic Python
- Graphs and averages

## Why this chapter exists

Build the mental model of layers, activations, losses, backpropagation, initialization, normalization, and optimization.

## Watch the model learn who wrote the ticket

The neural model reads both description and channel. It quickly learns that phone reports are often urgent because a front-desk worker already screened them. A new contractor will begin transcribing all calls.

Retraining can reduce loss by learning an unstable shortcut. Compare a model with and without the channel feature and test it during a shift in intake practice. Preserve the option to use channel for monitoring even if the predictor should ignore it.

!!! note "Enduring principle"
    Neural networks learn compositions of transformations; training adjusts those transformations to reduce loss.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Input batch</li><li>Forward activations</li><li>Compute loss</li><li>Update weights with gradients</li></ol>

## Core concepts

### Neurons And Layers

Neurons apply activations to weighted sums; layers stack these transforms into composable functions. Depth lets networks build hierarchical abstractions. See the [Neurons And Layers concept card](../../concepts/cards/neurons-and-layers.md).

**Example:** First layers in vision nets detect edges; deeper layers combine them into parts and objects.

**Evidence of understanding:** Inspect activation histograms per layer during training to catch dying ReLU or saturation.

### Activations

Activation functions introduce nonlinearity—ReLU, GELU, sigmoid—without which deep networks collapse to linear maps. Choice affects gradient flow and training stability. See the [Activations concept card](../../concepts/cards/activations.md).

**Example:** GELU in transformers smooths gradients compared to ReLU for language modeling at scale.

**Evidence of understanding:** Compare training convergence with ReLU versus GELU on the same architecture and seed.

### Backpropagation

Backpropagation applies the chain rule to compute gradients through layered computations efficiently. It enables training deep networks but requires careful initialization and normalization. See the [Backpropagation concept card](../../concepts/cards/backpropagation.md).

**Example:** One backward pass from loss to weights updates every layer in a classifier simultaneously.

**Evidence of understanding:** Verify gradients with finite differences on a tiny network for one batch.

### Batch Normalization

Batch normalization standardizes each feature channel using statistics estimated from the training batch, then applies learned scale and offset. At inference, the usual implementation uses stored running statistics. See the [Batch Normalization concept card](../../concepts/cards/batch-normalization.md).

**Example:** In a layer with two channels, compute a separate mean and variance for each channel across the training examples. The two channels need not have similar distributions.

**Evidence of understanding:** Hold the input fixed and check that inference does not depend on which other examples are in its batch.

### Optimizers

Optimizers like Adam, AdamW, and SGD with momentum adapt update rules beyond vanilla gradient descent. They affect convergence speed, final loss, and generalization. See the [Optimizers concept card](../../concepts/cards/optimizers.md).

**Example:** AdamW decouples weight decay from adaptive steps—common default for transformer fine-tuning.

**Evidence of understanding:** Compare final validation metric and training time for Adam versus SGD on the same task.

## Worked example

**Situation:** A neural scorer must capture nonlinear interactions among debt, income, and employment length for the lender's API.

**Baseline:** Single-layer logistic regression plateau on validation AUC.

**Application:** Train a two-hidden-layer MLP with ReLU, track train/val loss, inspect gradient norms for vanishing/exploding signals, apply batch normalization ablation.

**Test cases:** (1) Normal: batch size 64, stable learning rate. (2) Boundary: very small batch with noisy gradients. (3) Adversarial: all-zero input column after pipeline bug.

**Measurement:** Val AUC vs epoch, gradient norm percentiles, and latency per inference at batch 1.

**Design question:** At what point does adding layers stop improving the deny-recall slice?

## Worked walkthrough

### Trace the error backward through one hidden unit

In the fixture, the input is 1.5. The first weight is 0.8 and the bias is −0.2, giving a preactivation of 1.0. ReLU leaves it at 1.0. The output weight 1.2 and bias 0.1 produce 1.3 against target 1.0. With squared loss the slope at the output is 2 × (1.3 − 1.0) = 0.6.

For the output weight, multiply that slope by the hidden value, also 1.0, giving 0.6. For the first weight, pass the slope through the output weight, the ReLU derivative, and the input. The result is 0.6 × 1.2 × 1 × 1.5 = 1.08. If the hidden preactivation were negative, the ReLU derivative there would be zero and this path would contribute no gradient.

Batch normalization is an additional operation, absent from this tiny fixture. A conventional batch-normalized network uses batch statistics during training and running estimates during inference. It would be a separate change to the experiment. To isolate its effect, compare loss curves on the same split and rerun both systems under the inference settings they will use.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
def relu(x):
    return max(0.0, x)
x, w1, b1, w2, b2 = 1.5, 0.8, -0.2, 1.2, 0.1
hidden = relu(x * w1 + b1)
y = hidden * w2 + b2
loss = (y - 1.0) ** 2
grad_w2 = 2 * (y - 1.0) * hidden
print({"hidden": round(hidden, 3), "y": round(y, 3), "grad_w2": round(grad_w2, 3)})
```

## Engineering practice

Compute the displayed output-weight gradient by hand. Change the target in a copy of the fixture and predict the gradient's sign before running it.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/02-machine-learning-systems.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 2.4](../../labs/0204-neural-networks.md) for the local commands and test scaffold.

## Knowledge check

1. In the demonstration, the hidden activation is 1.0 and the prediction is 1.3. What gradient does it report for the output weight?
2. An input feature is zero in every training row. What contribution does it make to the first-layer weight gradients?
3. What would expose a train–serve mismatch on that feature?

??? question "Answer guidance"
    1. 0.6 in the supplied fixture.
    2. Its contribution is zero for the data loss. Weight decay may still change the weights.
    3. Compare feature values and null rates on the same raw examples processed by training and serving.

## Failure clinic

**Diagnosis exercise:** An input feature is zero in every training row. What contribution does it make to the first-layer weight gradients?

??? question "Diagnosis guidance"
    Its contribution is zero for the data loss. Weight decay may still change the weights.

## Evidence and further study

- James et al. — [An Introduction to Statistical Learning](https://www.statlearning.com/)
- Ioffe and Szegedy — [Batch Normalization](https://arxiv.org/abs/1502.03167)
- Mitchell — Machine Learning

## Continue

[← Unsupervised and Representation Learning](03-unsupervised-and-representation-learning.md) · [Course outline](index.md#course-outline){ .study-overview } · [Evaluation and Error Analysis →](05-evaluation-and-error-analysis.md)
{: .study-directions .study-directions--footer }
