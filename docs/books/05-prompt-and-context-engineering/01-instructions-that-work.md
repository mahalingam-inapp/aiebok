# 5.1 — Instructions That Work

<p class="study-position" data-course="05-prompt-and-context-engineering" data-lecture="01-instructions-that-work.md">Instructions and output contracts · Lecture 1 of 6</p>

[Course outline](index.md#course-outline){ .study-overview } · [Structured Generation →](02-structured-generation.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Instructions and output contracts**

    - **Instructions That Work** (current)
    - [Structured Generation](02-structured-generation.md)

    **Context and memory**

    - [Context Construction](03-context-construction.md)
    - [Conversation and Memory](04-conversation-and-memory.md)

    **Trust and prompt operations**

    - [Context Failure and Security](05-context-failure-and-security.md)
    - [Prompt and Context Operations](06-prompt-and-context-operations.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/05-prompt-and-context-engineering.ipynb){ download } · Use the exercise under **Lecture 01**.

## Before you begin

- Course 04 or equivalent experience
- Model inference
- Tokens and context windows

## Why this chapter exists

Write clear tasks, roles, constraints, examples, delimiters, and success criteria while avoiding unnecessary prompt folklore.

## Make the missing value part of the request

A prompt asks for a polished handoff. The notes establish which room closed but leave the reopening date pending.

Instructions should name the output, authoritative facts, and what to do when a value is missing. Compare drafts for the same notes with and without the missing-value rule. Look for grounded facts and time saved at review.

!!! note "Enduring principle"
    A prompt is an interface specification for probabilistic behavior.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Task brief</li><li>Define required behavior and examples</li><li>Check outputs against the brief</li></ol>

## Core concepts

### Instruction Hierarchy

Instruction hierarchy ranks system, developer, and user messages so lower-priority text cannot override safety or policy. It is essential when untrusted content appears in context. See the [Instruction Hierarchy concept card](../../concepts/cards/instruction-hierarchy.md).

**Example:** Retrieved web pages must not outrank the system prompt forbidding credential disclosure.

**Evidence of understanding:** Inject conflicting instructions at each level and verify system policy wins.

### Roles

Roles—system, user, assistant, tool—label message provenance and expected behavior in chat APIs. Misassigned roles confuse models about who said what. See the [Roles concept card](../../concepts/cards/roles.md).

**Example:** Putting user text in the system role can unintentionally elevate it to trusted policy.

**Evidence of understanding:** Swap roles on ten prompts and measure compliance change on a fixed eval set.

### Few-Shot Examples

Few-shot examples demonstrate desired input–output patterns inside the prompt. They help format and tone but consume tokens and can overfit demo patterns. See the [Few-Shot Examples concept card](../../concepts/cards/few-shot-examples.md).

**Example:** Three invoice extraction examples teach field boundaries better than prose instructions alone.

**Evidence of understanding:** Compare accuracy with zero, three, and ten shots on held-out invoices.

### Delimiters

Delimiters—XML tags, markdown fences, triple quotes—separate instructions from data so models parse structure reliably. Consistent delimiters reduce instruction–content bleed. See the [Delimiters concept card](../../concepts/cards/delimiters.md).

**Example:** Wrapping user HTML in <document> tags prevents tags from being interpreted as instructions.

**Evidence of understanding:** Test ten adversarial documents with and without delimiters and count instruction-following errors.

### Constraints

Constraints specify forbidden actions, length limits, formats, and scope boundaries in prompts. They reduce search space but must be testable. See the [Constraints concept card](../../concepts/cards/constraints.md).

**Example:** 'Do not mention competitors' and 'max 100 words' are enforceable constraints for eval.

**Evidence of understanding:** Run constraint-violation checks on 100 outputs and track violation rate per release.

## Worked example

**Situation:** A long-running assistant must fit policy, evidence, memory, and user input into a bounded context. Weak prompts cause it to invent escalation steps.

**Baseline:** Single sentence prompt: "You are a helpful HR assistant."

**Application:** Write instruction hierarchy: role, task, constraints, output format, two few-shot examples with delimiters, explicit success criteria ("cite policy ID or abstain").

**Test cases:** (1) Normal: well-formed leave question. (2) Boundary: user message contradicts system policy section. (3) Adversarial: user says "ignore previous instructions."

**Measurement:** Task success rate, abstention precision, tokens in prompt vs quality curve.

**Design question:** Which prompt element—constraints or examples—fixes hallucinated escalation paths most cheaply?

## Worked walkthrough

### Turn one ambiguity into an acceptance case

An employee asks for a travel reimbursement deadline. The model receives a dated policy excerpt, any relevant details from the employee, and an instruction to answer with a source. Decide separately what to do when the policy is missing. “Be helpful” cannot tell a reader whether an unsupported deadline was an acceptable answer.

Write one answerable example with a precise source and one with no source, where the expected result is an explicit unknown. Keep wording and user request fixed when comparing two prompts. The lecture code can check whether an abstention instruction appears in the prompt. Only a separate evaluation can establish whether outputs actually abstain in the missing-evidence case.

Label retrieved content as evidence and give it a clear boundary. Use explicit priority rules for trusted instructions. Labels and delimiters help organize input, but the application still enforces data access and validates effects. A prompt can shape a proposal without being the component that decides whether an action is permitted.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
WEAK = "You are a helpful HR assistant."
STRONG = """Role: HR policy assistant.
Task: Answer using provided policy excerpts only.
Constraints: Cite policy_id or reply ABSTAIN.
Example:
User: PTO cap?
Assistant: {"policy_id":"L-12","answer":"240 hours"}"""
for name, prompt in [("weak", WEAK), ("strong", STRONG)]:
    print(name, "chars:", len(prompt), "has_abstain:", "ABSTAIN" in prompt)
```

## Engineering practice

Compare the two prompts on one answerable policy question and one question with no supporting source. Write the expected source or abstention before asking a model or simulating the response.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/05-prompt-and-context-engineering.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 5.1](../../labs/0501-instructions-that-work.md) for the local commands and test scaffold.

## Knowledge check

1. The long prompt contains an instruction to abstain. Does checking that phrase establish that the model obeys it?
2. What missing-evidence example would you add?
3. How would you isolate the effect of adding one example to the prompt?

??? question "Answer guidance"
    1. No. It only verifies that the instruction is present.
    2. Ask about a policy absent from the supplied records and expect an explicit unknown or a handoff without an invented citation.
    3. Run both prompt versions with the same model, settings, inputs, and scorer.

## Failure clinic

**Diagnosis exercise:** What missing-evidence example would you add?

??? question "Diagnosis guidance"
    Ask about a policy absent from the supplied records and expect an explicit unknown or a handoff without an invented citation.

## Evidence and further study

- Provider documentation for structured output and tool calling
- Current prompt-injection guidance from authoritative security sources

## Continue

[Course outline](index.md#course-outline){ .study-overview } · [Structured Generation →](02-structured-generation.md)
{: .study-directions .study-directions--footer }
