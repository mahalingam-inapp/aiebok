# AI Software and Product Engineering

Technical course 09 · 3 sections · 6 lectures · 10–12 hours of lecture and practice time, plus the project

Use specifications, evaluations, secure development practices, and product discovery to deliver useful AI features.

[Start the first lecture](01-discovering-the-right-problem.md){ .md-button .md-button--primary .study-start data-course="09-ai-software-and-product-engineering" }
[Download the course notebook](../../assets/notebooks/09-ai-software-and-product-engineering.ipynb){ .md-button download }

## Practice case · The pull request nobody has time to review

Nadia’s scheduling team is asked to use a coding assistant to clear its backlog. The first demonstration creates a large change quickly. Reviewers now spend longer understanding the diffs and correcting edge cases. Nadia needs evidence that the entire workflow is getting better.

This fictional case continues through the lectures.

For a documented comparison, read [Two studies measured two different coding jobs](../../casebook/coding-productivity.md).

## Entry prerequisites

- Courses 05–08 or equivalent experience
- Software testing
- Product discovery basics

## Course outline

### Discovery and specifications

- [01 · Discovering the Right Problem](01-discovering-the-right-problem.md){ .study-lecture data-lecture="01-discovering-the-right-problem.md" }
- [02 · Specification-Driven Development](02-specification-driven-development.md){ .study-lecture data-lecture="02-specification-driven-development.md" }

**Checkpoint**

Write a baseline workflow and one measurable acceptance case before adding a model.

??? success "Compare your answer"
    For a policy help desk, record the current search workflow. Add an acceptance case requiring a current source for an answered question.

### Development and testing

- [03 · AI-Native Development Workflow](03-ai-native-development-workflow.md){ .study-lecture data-lecture="03-ai-native-development-workflow.md" }
- [04 · Testing AI Systems](04-testing-ai-systems.md){ .study-lecture data-lecture="04-testing-ai-systems.md" }

**Checkpoint**

Turn a rejection behavior into a test that fails for a plausible but incorrect answer.

??? success "Compare your answer"
    Supply a request with no current evidence and expect abstention. An invented answer with plausible wording fails the check.

### Experience and value

- [05 · Human-Centered AI UX](05-human-centered-ai-ux.md){ .study-lecture data-lecture="05-human-centered-ai-ux.md" }
- [06 · Experiments, Adoption, and Value](06-experiments-adoption-and-value.md){ .study-lecture data-lecture="06-experiments-adoption-and-value.md" }

**Checkpoint**

Name a user-facing fallback and a guardrail metric for a pilot.

??? success "Compare your answer"
    Provide a link to the manual policy route. A wrong scope or unsupported critical instruction blocks expansion even if the pilot saves time.

## Notebook workshop

Add an out-of-scope case. Decide what an acceptable handoff looks like and check that the demonstration follows it.

Both executable acceptance examples pass; changing the abstention behavior should fail the second case. The notebook includes the workshop and its checks. [Course code sample](../../code-samples/09-spec-driven-development.py) · [Notebook setup](../../labs/notebooks/index.md)

<span id="book-project"></span>

## Course project

### Start here

Use the acceptance examples in the workshop and pick one routine and one missing-evidence request for a policy assistant. [Download the course notebook](../../assets/notebooks/09-ai-software-and-product-engineering.ipynb){ download }.

### What to submit

Submit a small patch or mock implementation, an acceptance spec, its test results, and two sentences a user sees when the assistant must hand off.

### How to check your work

The ordinary case still passes. The missing-evidence case fails against a permissive baseline and passes against your candidate without a write or an invented answer.

## Suggested three-week schedule

- **Week 1:** Complete the first section and its checkpoint.
- **Week 2:** Complete the second section and start the project.
- **Week 3:** Complete the final section and the notebook workshop. Evaluate and review the project.

## Self-review

- Compare your lecture and section answers with the supplied guidance.
- Run the notebook workshop and save the output for the original and changed case.
- Use the course project's checks to review your submission. Include a case where your approach fails or needs a handoff.

## Anchor readings

- Repository contribution and test documentation
- Architecture Decision Record guidance and product experiment literature

[All courses](../../courses/index.md) · [Learning paths](../../getting-started/learning-paths/index.md)
