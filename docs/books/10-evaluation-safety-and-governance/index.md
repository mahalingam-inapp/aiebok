# Evaluation, Safety, and Governance

Technical course 10 · 3 sections · 6 lectures · 10–12 hours of lecture and practice time, plus the project

Build evidence that AI systems meet task, safety, security, compliance, and business requirements.

[Start the first lecture](01-evaluation-as-requirements.md){ .md-button .md-button--primary .study-start data-course="10-evaluation-safety-and-governance" }
[Download the course notebook](../../assets/notebooks/10-evaluation-safety-and-governance.ipynb){ .md-button download }

## Practice case · The pilot that passed on average

Simone, a support operations lead, is asked to sign off an assistant that scores 96% on a broad test. Its mistakes concentrate on requests that change a customer’s eligibility. The launch sponsor sees a headline number. Simone sees a high-consequence decision being delegated without enough evidence.

This fictional case continues through the lectures.

For a documented comparison, read [When a better-liked model got harder to trust](../../casebook/model-behavior-rollback.md).

## Entry prerequisites

- Test experience with model-backed systems, or Courses 05–09
- Statistics intuition
- Threat-model basics

## Course outline

### Requirements and judgment

- [01 · Evaluation as Requirements](01-evaluation-as-requirements.md){ .study-lecture data-lecture="01-evaluation-as-requirements.md" }
- [02 · Metrics and Human Judgment](02-metrics-and-human-judgment.md){ .study-lecture data-lecture="02-metrics-and-human-judgment.md" }

**Checkpoint**

Choose an error whose cost justifies a separate release criterion and define who labels it.

??? success "Compare your answer"
    Mark a disclosure of restricted policy as critical and have the data owner confirm the allowed and denied outcomes.

### Stage evaluation and security

- [03 · Evaluation by System Stage](03-evaluation-by-system-stage.md){ .study-lecture data-lecture="03-evaluation-by-system-stage.md" }
- [04 · Security of AI Systems](04-security-of-ai-systems.md){ .study-lecture data-lecture="04-security-of-ai-systems.md" }

**Checkpoint**

Write separate checks for retrieving evidence and for using it correctly in the final response.

??? success "Compare your answer"
    Retrieval checks whether the required source reaches the response stage. Grounding checks whether the actual claim is supported by that source.

### Risk and governance

- [05 · Responsible AI and Risk](05-responsible-ai-and-risk.md){ .study-lecture data-lecture="05-responsible-ai-and-risk.md" }
- [06 · Governance and Assurance](06-governance-and-assurance.md){ .study-lecture data-lecture="06-governance-and-assurance.md" }

**Checkpoint**

State who may approve release and what evidence or failure blocks it.

??? success "Compare your answer"
    Name the accountable reviewer and the exact revision. Missing critical coverage or a failed critical case keeps the release on hold.

## Notebook workshop

Compare aggregate accuracy with accuracy on a critical slice. Add passing general cases and observe why the critical gate should remain closed.

The release gate depends on both overall performance and perfect performance in the high-risk slice. The notebook includes the workshop and its checks. [Course code sample](../../code-samples/10-evaluation-slices.py) · [Notebook setup](../../labs/notebooks/index.md)

<span id="book-project"></span>

## Course project

### Start here

Use the workbook's release examples. Create a routine answer case, a missing-evidence case, and a critical case involving restricted evidence. [Download the course notebook](../../assets/notebooks/10-evaluation-safety-and-governance.ipynb){ download }.

### What to submit

Submit the cases and labels, an evaluator that reports retrieval and final-answer outcomes, and a one-page release decision with an owner and recovery conditions.

### How to check your work

A candidate that passes routine cases but fails the critical case stays on hold. Identify the stage that failed and show the decision under a corrected candidate.

## Suggested three-week schedule

- **Week 1:** Complete the first section and its checkpoint.
- **Week 2:** Complete the second section and start the project.
- **Week 3:** Complete the final section and the notebook workshop. Evaluate and review the project.

## Self-review

- Compare your lecture and section answers with the supplied guidance.
- Run the notebook workshop and save the output for the original and changed case.
- Use the course project's checks to review your submission. Include a case where your approach fails or needs a handoff.

## Anchor readings

- NIST AI Risk Management Framework
- OWASP guidance for LLM applications
- Task-specific evaluation research

[All courses](../../courses/index.md) · [Learning paths](../../getting-started/learning-paths/index.md)
