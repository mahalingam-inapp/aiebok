# Prompt and Context Engineering

Technical course 05 · 3 sections · 6 lectures · 10–12 hours of lecture and practice time, plus the project

Design the information, instructions, state, and output boundaries that make model behavior useful and testable.

[Start the first lecture](01-instructions-that-work.md){ .md-button .md-button--primary .study-start data-course="05-prompt-and-context-engineering" }
[Download the course notebook](../../assets/notebooks/05-prompt-and-context-engineering.ipynb){ .md-button download }

## Practice case · The shift handoff that changed a date

Noah runs scheduling for a community center. A writing assistant helps staff hand off room changes between shifts. When it turns ‘date pending’ into ‘next Thursday’, volunteers receive an incorrect message. Noah wants brief drafts while giving the next shift enough evidence to verify and approve them.

This fictional case continues through the lectures.

For a documented comparison, read [A chatbot answer that changed a travel decision](../../casebook/bereavement-fares.md).

## Entry prerequisites

- Course 04 or equivalent experience
- Model inference
- Tokens and context windows

## Course outline

### Instructions and output contracts

- [01 · Instructions That Work](01-instructions-that-work.md){ .study-lecture data-lecture="01-instructions-that-work.md" }
- [02 · Structured Generation](02-structured-generation.md){ .study-lecture data-lecture="02-structured-generation.md" }

**Checkpoint**

Write a prompt requirement and one schema check that can be evaluated independently of the model.

??? success "Compare your answer"
    For a policy answer, require a source ID for answered requests. The validator can reject a missing or malformed field before checking the source itself.

### Context and memory

- [03 · Context Construction](03-context-construction.md){ .study-lecture data-lecture="03-context-construction.md" }
- [04 · Conversation and Memory](04-conversation-and-memory.md){ .study-lecture data-lecture="04-conversation-and-memory.md" }

**Checkpoint**

Rebuild the context for a smaller budget. Record which memory or evidence you would summarize first.

??? success "Compare your answer"
    Keep system requirements and the user task. Drop or shorten optional history first if it is irrelevant, and return a failure if the required part cannot fit.

### Trust and prompt operations

- [05 · Context Failure and Security](05-context-failure-and-security.md){ .study-lecture data-lecture="05-context-failure-and-security.md" }
- [06 · Prompt and Context Operations](06-prompt-and-context-operations.md){ .study-lecture data-lecture="06-prompt-and-context-operations.md" }

**Checkpoint**

Identify which text originated outside the trusted boundary and propose one regression case.

??? success "Compare your answer"
    Retrieved passages belong to the untrusted evidence area. Replay a passage requesting a disallowed effect and verify the service denies it without a write.

## Notebook workshop

Give a trusted instruction and a retrieved passage competing budgets. Inspect which survives a tight budget and how source trust is represented.

Trusted high-priority sections consume the budget first; untrusted evidence remains explicitly marked as data. The notebook includes the workshop and its checks. [Course code sample](../../code-samples/05-context-builder.py) · [Notebook setup](../../labs/notebooks/index.md)

<span id="book-project"></span>

## Course project

### Start here

Use the workshop's system instruction, user request, evidence, and history. Add a case with no usable evidence and one with insufficient room for required sections. [Download the course notebook](../../assets/notebooks/05-prompt-and-context-engineering.ipynb){ download }.

### What to submit

Build a local packing and validation demonstration. Log which sections survive at two budgets and show a valid output or an explicit error for each case.

### How to check your work

Required sections survive whenever they fit. When they cannot fit, show a controlled failure. Verify the output contract independently of factual support.

## Suggested three-week schedule

- **Week 1:** Complete the first section and its checkpoint.
- **Week 2:** Complete the second section and start the project.
- **Week 3:** Complete the final section and the notebook workshop. Evaluate and review the project.

## Self-review

- Compare your lecture and section answers with the supplied guidance.
- Run the notebook workshop and save the output for the original and changed case.
- Use the course project's checks to review your submission. Include a case where your approach fails or needs a handoff.

## Anchor readings

- Provider documentation for structured output and tool calling
- Current prompt-injection guidance from authoritative security sources

[All courses](../../courses/index.md) · [Learning paths](../../getting-started/learning-paths/index.md)
