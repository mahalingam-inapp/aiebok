# 2.2 — Supervised Learning

<p class="study-position" data-course="02-machine-learning-systems" data-lecture="02-supervised-learning.md">Problem framing and supervised models · Lecture 2 of 6</p>

[← Problems, Data, and Baselines](01-problems-data-and-baselines.md) · [Course outline](index.md#course-outline){ .study-overview } · [Unsupervised and Representation Learning →](03-unsupervised-and-representation-learning.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Problem framing and supervised models**

    - [Problems, Data, and Baselines](01-problems-data-and-baselines.md)
    - **Supervised Learning** (current)

    **Representations and neural networks**

    - [Unsupervised and Representation Learning](03-unsupervised-and-representation-learning.md)
    - [Neural Networks](04-neural-networks.md)

    **Evidence and lifecycle**

    - [Evaluation and Error Analysis](05-evaluation-and-error-analysis.md)
    - [The ML Lifecycle](06-the-ml-lifecycle.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/02-machine-learning-systems.ipynb){ download } · Use the exercise under **Lecture 02**.

## Before you begin

- Course 01 or equivalent experience
- Basic Python
- Graphs and averages

## Why this chapter exists

Understand regression and classification as function approximation under a chosen loss. Connect linear models, trees, and neural networks through their assumptions.

## What gets more expensive when a threshold moves?

The model sees 100 urgent and 900 ordinary requests. Moving the priority threshold catches 8 more urgent cases and adds 35 ordinary cases to the priority queue.

The policy trade-off is measurable. Estimate effects on urgent misses and technician capacity separately, then ask who can absorb the additional reviews. A change that increases recall can still fail if it creates a queue long enough to delay all urgent work.

!!! note "Enduring principle"
    The best model is the simplest one that meets the real decision requirement.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Features and labels</li><li>Predict probabilities</li><li>Update weights</li><li>Score held-out predictions</li></ol>

## Core concepts

### Regression

Regression predicts continuous targets—latency, revenue, temperature—by minimizing loss over numeric outputs. Choice of loss (MSE, Huber) reflects outlier sensitivity in operations. See the [Regression concept card](../../concepts/cards/regression.md).

**Example:** Forecasting queue wait time uses regression; thresholds on predicted minutes trigger staffing alerts.

**Evidence of understanding:** Compare MAE and RMSE on a holdout set and inspect worst 5% errors for systematic bias.

### Classification

Classification assigns inputs to discrete categories via scores converted to labels. Thresholds, class imbalance, and cost asymmetry matter as much as raw accuracy. See the [Classification concept card](../../concepts/cards/classification.md).

**Example:** Binary fraud classification at 0.5 default threshold wastes money when false positives cost $2 and false negatives cost $200.

**Evidence of understanding:** Publish confusion matrix and per-class recall on a stratified validation set.

### Loss Functions

Loss functions score how wrong predictions are and drive optimization—cross-entropy for classes, MSE for regression, custom losses for ranking. The loss encodes what the system is punished for. See the [Loss Functions concept card](../../concepts/cards/loss-functions.md).

**Example:** Using focal loss down-weights easy negatives so a rare-defect detector trains on hard examples.

**Evidence of understanding:** Train with two losses on the same data and compare which aligns with the business metric.

### Regularization

Regularization penalizes complexity—L2 weight decay, dropout, early stopping—to improve generalization. It trades training fit for deployment stability. See the [Regularization concept card](../../concepts/cards/regularization.md).

**Example:** Dropout on a small tabular network prevents memorizing 500 rows of customer data.

**Evidence of understanding:** Plot train versus validation loss with and without regularization and note the generalization gap.

### Optimization

Optimization finds parameters that minimize loss—SGD, Adam, learning-rate schedules, and batch size interact with convergence speed and final quality. See the [Optimization concept card](../../concepts/cards/optimization.md).

**Example:** A too-high learning rate oscillates; too-low wastes GPU hours on a plateau.

**Evidence of understanding:** Log loss per step for three learning rates and pick the fastest stable convergence.

## Worked example

**Situation:** The lender must predict default risk from twelve numeric features with interpretability requirements for compliance.

**Baseline:** Linear logistic regression with L2 regularization—coefficients readable by auditors.

**Application:** Implement linear and small tree models, compare loss curves, inspect coefficient signs vs domain expectations, and choose the simplest meeting recall@deny threshold.

**Test cases:** (1) Normal: mid-range credit utilization. (2) Boundary: missing income imputed to median. (3) Adversarial: extreme outliers in debt-to-income after unit confusion (dollars vs cents).

**Measurement:** Recall on deny class, Brier score, and coefficient stability under bootstrap.

**Design question:** When would a tree ensemble beat linear regression without violating interpretability requirements?

## Worked walkthrough

### Follow one weight update before fitting a classifier

Start with a bias and one feature weight, both zero. For the first fixture row [1, 0.5] and label 0, the score is zero and the sigmoid turns it into 0.5. The gradient of binary cross-entropy with respect to the score is p − y, which is 0.5 here. Multiply by each input coordinate to get gradients 0.5 and 0.25. At learning rate 0.3, one update makes the weights −0.15 and −0.075.

The next example sees the changed weights. This is an online update within the training loop, so the row order affects the intermediate path. The fitted score is still separate from the decision threshold. If missing an urgent request costs more than sending a routine one to review, change the downstream threshold and compare both errors on fixed validation cases.

In the extension, add an L2 penalty to the feature weight by adding a term proportional to the weight to its gradient. Keep the bias unpenalized and the split fixed. Strong regularization can shrink useful weights too, so a smaller norm is evidence that the term acted, not evidence of a better classifier.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
X = [[1.0, 0.5], [1.0, 1.2], [1.0, 2.0]]
y = [0, 0, 1]
w = [0.0, 0.0]
lr = 0.3
for _ in range(30):
    for xi, yi in zip(X, y):
        z = sum(wj*xij for wj, xij in zip(w, xi))
        pred = 1 / (1 + pow(2.718281828, -z))
        err = pred - yi
        w = [wj - lr * err * xij for wj, xij in zip(w, xi)]
print("weights:", [round(v, 3) for v in w])
```

## Engineering practice

Run the logistic regression demo. Record its weights, add a small L2 penalty to the gradient, then compare how the weight magnitudes change on the same rows.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/02-machine-learning-systems.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 2.2](../../labs/0202-supervised-learning.md) for the local commands and test scaffold.

## Knowledge check

1. Two classifiers have equal overall accuracy. One misses more positive cases. Which error count identifies that difference?
2. Training loss falls while held-out loss rises. What would you compare before adding a larger model?
3. Why should the threshold be held fixed when first comparing two training methods?

??? question "Answer guidance"
    1. False negatives. Also report the denominator of positive cases when comparing recall.
    2. Compare stronger regularization or a simpler model on the same split.
    3. It separates changes in predictions from changes in the action rule. Evaluate threshold changes separately.

## Failure clinic

**Diagnosis exercise:** Training loss falls while held-out loss rises. What would you compare before adding a larger model?

??? question "Diagnosis guidance"
    Compare stronger regularization or a simpler model on the same split.

## Evidence and further study

- James et al. — [An Introduction to Statistical Learning](https://www.statlearning.com/)
- Ioffe and Szegedy — [Batch Normalization](https://arxiv.org/abs/1502.03167)
- Mitchell — Machine Learning

## Continue

[← Problems, Data, and Baselines](01-problems-data-and-baselines.md) · [Course outline](index.md#course-outline){ .study-overview } · [Unsupervised and Representation Learning →](03-unsupervised-and-representation-learning.md)
{: .study-directions .study-directions--footer }
