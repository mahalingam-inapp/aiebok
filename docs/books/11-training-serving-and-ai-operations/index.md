# Training, Serving, and AI Operations

Technical course 11 · 3 sections · 6 lectures · 10–12 hours of lecture and practice time, plus the project

Understand model adaptation, efficient inference, deployment, observability, release, and lifecycle operations.

[Start the first lecture](01-choosing-adaptation.md){ .md-button .md-button--primary .study-start data-course="11-training-serving-and-ai-operations" }
[Download the course notebook](../../assets/notebooks/11-training-serving-and-ai-operations.ipynb){ .md-button download }

## Practice case · The supplier assistant that learned last year’s policy

Wei operates an assistant for a purchasing team. The team wants a consistent approval format and accurate current pricing guidance, but contract terms can change weekly. A pilot must also survive peak workload on order day with an identifiable release and rollback decision.

This fictional case continues through the lectures.

For a documented comparison, read [When a better-liked model got harder to trust](../../casebook/model-behavior-rollback.md).

## Entry prerequisites

- Courses 02, 04, and 10 or equivalent experience
- Containers and APIs
- Performance measurement

## Course outline

### Model adaptation and post-training

- [01 · Choosing Adaptation](01-choosing-adaptation.md){ .study-lecture data-lecture="01-choosing-adaptation.md" }
- [02 · Post-Training Methods](02-post-training-methods.md){ .study-lecture data-lecture="02-post-training-methods.md" }

**Checkpoint**

Specify a behavior where prompt changes are a reasonable baseline before considering an adapter.

??? success "Compare your answer"
    Start with a prompt for inconsistent output format. Keep representative unseen requests so you can tell whether an adapter adds a real benefit.

### Datasets and inference infrastructure

- [03 · Dataset Engineering](03-dataset-engineering.md){ .study-lecture data-lecture="03-dataset-engineering.md" }
- [04 · Inference Infrastructure](04-inference-infrastructure.md){ .study-lecture data-lecture="04-inference-infrastructure.md" }

**Checkpoint**

Describe a held-out slice and a serving constraint. Explain which one affects training versus deployment.

??? success "Compare your answer"
    Hold out an unseen request family to measure learned behavior. A latency or memory limit constrains deployment even if that slice passes.

### Deployment and operations

- [05 · Deployment and Routing](05-deployment-and-routing.md){ .study-lecture data-lecture="05-deployment-and-routing.md" }
- [06 · LLMOps](06-llmops.md){ .study-lecture data-lecture="06-llmops.md" }

**Checkpoint**

Compare routing choices and write a rollback trigger in terms of latency and quality.

??? success "Compare your answer"
    Compare the same workload at the same offered load. Revert if the candidate exceeds the stated tail latency budget or fails a required quality case.

## Notebook workshop

Compare the router's decisions for a simple task and a high-risk task. Draft a separate held-out evaluation for any future fine-tune.

In the applied exercise for Lecture 02, you will train a rank-one adapter and evaluate held-out inputs.

Low-risk simple work routes to the cheaper model; high-risk work routes to the higher-quality model. The notebook includes the workshop and its checks. [Course code sample](../../code-samples/11-model-router.py) · [Notebook setup](../../labs/notebooks/index.md)

<span id="book-project"></span>

## Course project

### Start here

Use the workbook's local routing demonstration. Create one request needing a current policy, one needing consistent output shape, and one that cannot use the hosted route. [Download the course notebook](../../assets/notebooks/11-training-serving-and-ai-operations.ipynb){ download }.

### What to submit

Submit the smallest suitable intervention per case and a local replay of normal routing, a hold or fallback, and rollback. Use fixture scores and label them as such.

### How to check your work

Preserve the same request and measurement for the baseline and candidate. A route that violates a data requirement is excluded before cost comparison. Replay at least one request after rollback.

## Suggested three-week schedule

- **Week 1:** Complete the first section and its checkpoint.
- **Week 2:** Complete the second section and start the project.
- **Week 3:** Complete the final section and the notebook workshop. Evaluate and review the project.

## Self-review

- Compare your lecture and section answers with the supplied guidance.
- Run the notebook workshop and save the output for the original and changed case.
- Use the course project's checks to review your submission. Include a case where your approach fails or needs a handoff.

## Anchor readings

- Hu et al. — LoRA
- Ouyang et al. — InstructGPT
- Official inference-server documentation

[All courses](../../courses/index.md) · [Learning paths](../../getting-started/learning-paths/index.md)
