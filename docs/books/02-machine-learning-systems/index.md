# Machine Learning Systems

Technical course 02 · 3 sections · 6 lectures · 10–12 hours of lecture and practice time, plus the project

Learn how models are trained, validated, diagnosed, and integrated into reliable software systems.

[Start the first lecture](01-problems-data-and-baselines.md){ .md-button .md-button--primary .study-start data-course="02-machine-learning-systems" }
[Download the course notebook](../../assets/notebooks/02-machine-learning-systems.ipynb){ .md-button download }

## Practice case · The repairs that arrive after moving day

Daniel coordinates maintenance for a housing cooperative. Residents sometimes wait several days for a repair because the mobile form sends sparse descriptions into the same queue as rich phone reports. The board funds one pilot. Daniel can promise faster triage only if mobile requests and uncommon repair types see the same benefit.

This fictional case continues through the lectures.

For a documented comparison, read [The errors a face-matching average hides](../../casebook/face-matching.md).

## Entry prerequisites

- Course 01 or equivalent experience
- Basic Python
- Graphs and averages

## Course outline

### Problem framing and supervised models

- [01 · Problems, Data, and Baselines](01-problems-data-and-baselines.md){ .study-lecture data-lecture="01-problems-data-and-baselines.md" }
- [02 · Supervised Learning](02-supervised-learning.md){ .study-lecture data-lecture="02-supervised-learning.md" }

**Checkpoint**

Define a prediction cutoff and a naive baseline. Identify a feature available only after the cutoff.

??? success "Compare your answer"
    For ticket routing, freeze features at intake. Use the most frequent class as a baseline. The eventual closing team is unavailable at intake.

### Representations and neural networks

- [03 · Unsupervised and Representation Learning](03-unsupervised-and-representation-learning.md){ .study-lecture data-lecture="03-unsupervised-and-representation-learning.md" }
- [04 · Neural Networks](04-neural-networks.md){ .study-lecture data-lecture="04-neural-networks.md" }

**Checkpoint**

Compare fitting a line with learning an intermediate representation. Name an input for which a line would be inadequate.

??? success "Compare your answer"
    A line can model wait time increasing at a constant rate. If a queue slows sharply when staffing runs out, compare with a representation that can capture that change.

### Evidence and lifecycle

- [05 · Evaluation and Error Analysis](05-evaluation-and-error-analysis.md){ .study-lecture data-lecture="05-evaluation-and-error-analysis.md" }
- [06 · The ML Lifecycle](06-the-ml-lifecycle.md){ .study-lecture data-lecture="06-the-ml-lifecycle.md" }

**Checkpoint**

Define a holdout slice and a rollback trigger. Explain which metric would detect the failure first.

??? success "Compare your answer"
    Hold out a later shift. Monitor schema errors immediately and compare that shift's labeled prediction errors when outcomes arrive.

## Notebook workshop

Add a held-out point and compare the trained line with the mean of the training labels. Keep the held-out point outside DATA.

Loss should decline while the learned line approaches the data-generating relationship y = 2x + 1. The notebook includes the workshop and its checks. [Course code sample](../../code-samples/02-gradient-descent.py) · [Notebook setup](../../labs/notebooks/index.md)

<span id="book-project"></span>

## Course project

### Start here

Use the workbook line and training-label mean as predictors. Reserve the existing point (4, 9) and add two later observations, recording their values before fitting. [Download the course notebook](../../assets/notebooks/02-machine-learning-systems.ipynb){ download }.

### What to submit

Submit the fixture, both sets of predictions, absolute error by observation, and an example of a signal to monitor after deployment.

### How to check your work

The held-out points never enter fitting. Report the error of both predictors on all held-out points and explain how a schema failure would be noticed before labels arrive.

## Suggested three-week schedule

- **Week 1:** Complete the first section and its checkpoint.
- **Week 2:** Complete the second section and start the project.
- **Week 3:** Complete the final section and the notebook workshop. Evaluate and review the project.

## Self-review

- Compare your lecture and section answers with the supplied guidance.
- Run the notebook workshop and save the output for the original and changed case.
- Use the course project's checks to review your submission. Include a case where your approach fails or needs a handoff.

## Anchor readings

- James et al. — [An Introduction to Statistical Learning](https://www.statlearning.com/)
- Ioffe and Szegedy — [Batch Normalization](https://arxiv.org/abs/1502.03167)
- Mitchell — Machine Learning

[All courses](../../courses/index.md) · [Learning paths](../../getting-started/learning-paths/index.md)
