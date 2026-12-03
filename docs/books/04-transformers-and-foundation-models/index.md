# Transformers and Foundation Models

Technical course 04 · 3 sections · 6 lectures · 10–12 hours of lecture and practice time, plus the project

Understand the architecture, training, inference, and model families behind modern generative AI.

[Start the first lecture](01-sequence-models-before-transformers.md){ .md-button .md-button--primary .study-start data-course="04-transformers-and-foundation-models" }
[Download the course notebook](../../assets/notebooks/04-transformers-and-foundation-models.ipynb){ .md-button download }

## Practice case · The meeting notes with the wrong owner

Asha reviews action items extracted from messy project transcripts. A teammate named twice is incorrectly assigned ownership for a different task. She needs a way to explain the failure to the project lead and compare a small local model with a hosted candidate without asking the team to trust the larger model by default.

This fictional case continues through the lectures.

For a documented comparison, read [When a better-liked model got harder to trust](../../casebook/model-behavior-rollback.md).

## Entry prerequisites

- Courses 01–03 or equivalent experience
- Matrix multiplication intuition
- Neural-network basics

## Course outline

### Sequence models and attention

- [01 · Sequence Models Before Transformers](01-sequence-models-before-transformers.md){ .study-lecture data-lecture="01-sequence-models-before-transformers.md" }
- [02 · Attention](02-attention.md){ .study-lecture data-lecture="02-attention.md" }

**Checkpoint**

Trace one attention query and identify which key contributes most to the weighted result.

??? success "Compare your answer"
    Multiply each value by its weight. The largest weight identifies the largest share of mixing, although the value magnitude also affects the result.

### Transformer blocks and training

- [03 · The Transformer Block](03-the-transformer-block.md){ .study-lecture data-lecture="03-the-transformer-block.md" }
- [04 · Training Foundation Models](04-training-foundation-models.md){ .study-lecture data-lecture="04-training-foundation-models.md" }

**Checkpoint**

Draw the path through attention and the feed-forward block. Mark where training computes a loss.

??? success "Compare your answer"
    Trace the input through attention with a residual path, then through the feed-forward layer with another residual path. The training loss is evaluated against the task output.

### Decoding and model selection

- [05 · Inference and Sampling](05-inference-and-sampling.md){ .study-lecture data-lecture="05-inference-and-sampling.md" }
- [06 · Model Families and Selection](06-model-families-and-selection.md){ .study-lecture data-lecture="06-model-families-and-selection.md" }

**Checkpoint**

Compare decoding distributions at two temperatures. Pick a model selection metric for repeatability.

??? success "Compare your answer"
    With fixed logits, lower temperature concentrates probability on the leading token. Re-run matched prompts and measure how often their verified outcome changes.

## Notebook workshop

Keep logits fixed, vary temperature, and compare the probability of the leading token. Explain why selection still needs a task-level evaluation.

The query-aligned value receives more attention, and lower temperature concentrates the sampling distribution. The notebook includes the workshop and its checks. [Course code sample](../../code-samples/04-attention-sampling.py) · [Notebook setup](../../labs/notebooks/index.md)

<span id="book-project"></span>

## Course project

### Start here

Use the attention and decoding cells. Start with two values 2 and 8 and weights 0.25 and 0.75. Use the workbook's fixed logits for decoding. [Download the course notebook](../../assets/notebooks/04-transformers-and-foundation-models.ipynb){ download }.

### What to submit

Submit a trace of one weighted sum with and without a mask, a temperature comparison, and a one-page memo for choosing a model on a stated task.

### How to check your work

Show 6.5 before masking and 2 after masking the second value. The colder distribution should assign more mass to the top logit. Distinguish those measured fixture results from task quality still to be evaluated.

## Suggested three-week schedule

- **Week 1:** Complete the first section and its checkpoint.
- **Week 2:** Complete the second section and start the project.
- **Week 3:** Complete the final section and the notebook workshop. Evaluate and review the project.

## Self-review

- Compare your lecture and section answers with the supplied guidance.
- Run the notebook workshop and save the output for the original and changed case.
- Use the course project's checks to review your submission. Include a case where your approach fails or needs a handoff.

## Anchor readings

- Vaswani et al. — [Attention Is All You Need](https://arxiv.org/abs/1706.03762)
- Ba, Kiros, and Hinton — [Layer Normalization](https://arxiv.org/abs/1607.06450)
- Xiong et al. — [On Layer Normalization in the Transformer Architecture](https://proceedings.mlr.press/v119/xiong20b.html)
- Devlin et al. — [BERT](https://arxiv.org/abs/1810.04805)
- Brown et al. — [Language Models are Few-Shot Learners](https://arxiv.org/abs/2005.14165)

[All courses](../../courses/index.md) · [Learning paths](../../getting-started/learning-paths/index.md)
