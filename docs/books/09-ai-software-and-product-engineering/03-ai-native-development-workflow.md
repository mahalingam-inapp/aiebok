# 9.3 — AI-Native Development Workflow

<p class="study-position" data-course="09-ai-software-and-product-engineering" data-lecture="03-ai-native-development-workflow.md">Development and testing · Lecture 3 of 6</p>

[← Specification-Driven Development](02-specification-driven-development.md) · [Course outline](index.md#course-outline){ .study-overview } · [Testing AI Systems →](04-testing-ai-systems.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Discovery and specifications**

    - [Discovering the Right Problem](01-discovering-the-right-problem.md)
    - [Specification-Driven Development](02-specification-driven-development.md)

    **Development and testing**

    - **AI-Native Development Workflow** (current)
    - [Testing AI Systems](04-testing-ai-systems.md)

    **Experience and value**

    - [Human-Centered AI UX](05-human-centered-ai-ux.md)
    - [Experiments, Adoption, and Value](06-experiments-adoption-and-value.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/09-ai-software-and-product-engineering.ipynb){ download } · Use the exercise under **Lecture 03**.

## Before you begin

- Courses 05–08 or equivalent experience
- Software testing
- Product discovery basics

## Why this chapter exists

Organize repositories, instructions, skills, context files, branches, reviews, tests, and coding-agent collaboration.

## Make the reviewer’s job concrete

The assistant proposes rewriting a scheduler and several unrelated files. The change is hard to validate, and nobody can tell which edit solved the original issue.

Use small proposals with a scoped diff, tests, and assumptions. Read the diff before expansion and ask for a separate change when behavior outside the agreed task would move.

!!! note "Enduring principle"
    AI accelerates change production, making specification and verification more important.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Repository and change brief</li><li>Propose a bounded patch</li><li>Run checks and review the diff</li></ol>

## Core concepts

### Repo Instructions

Repo instructions—AGENTS.md, CONTRIBUTING—orient coding agents to build, test, and review conventions. They reduce wrong-file edits and skipped tests. See the [Repo Instructions concept card](../../concepts/cards/repo-instructions.md).

**Example:** Instructions specify pytest command, lint rules, and forbidden directories.

**Evidence of understanding:** Run agent on sample task and measure review comments tied to instruction violations.

### Skills

Skills package reusable agent capabilities—prompts, scripts, checklists—for specific tasks in Cursor and similar tools. They encode institutional workflow knowledge. See the [Skills concept card](../../concepts/cards/skills.md).

**Example:** A 'create PR' skill runs tests, drafts description template, and calls gh CLI.

**Evidence of understanding:** Compare task success rate with skill versus generic agent on three repo tasks.

### Context Files

Context files—.cursorrules, architecture docs—supply persistent project knowledge to coding agents. Stale context misleads worse than no context. See the [Context Files concept card](../../concepts/cards/context-files.md).

**Example:** Architecture.md describes service boundaries so agent edits correct package.

**Evidence of understanding:** Update context file when ADR changes and note version in agent traces.

### Ai Coding Agents

AI coding agents autonomously edit repositories given goals, tools, and constraints. They amplify throughput but require specs, tests, and human review. See the [Ai Coding Agents concept card](../../concepts/cards/ai-coding-agents.md).

**Example:** Agent implements feature branch with tests; human reviews diff before merge.

**Evidence of understanding:** Track defect density and review time per agent-generated PR versus human-only.

### Code Review

Code review evaluates correctness, security, and maintainability of changes—including agent-written code. It remains accountability gate before merge. See the [Code Review concept card](../../concepts/cards/code-review.md).

**Example:** Reviewer checks agent did not skip auth on new endpoint despite passing happy-path tests.

**Evidence of understanding:** Measure post-merge incident rate for agent-authored versus human-authored merges.

## Worked example

**Situation:** Team uses AI coding agents to implement onboarding; velocity rises but review burden spikes.

**Baseline:** Ad-hoc prompting in IDE with no repo instructions or test gates.

**Application:** Add AGENTS.md, skills for domain tasks, context files for architecture, require PR templates with eval evidence, compare review time across two assistant workflows.

**Test cases:** (1) Normal: bounded bugfix with tests. (2) Boundary: cross-module refactor. (3) Adversarial: agent adds silent dependency on deprecated API.

**Measurement:** PR review minutes, defect escape rate, test coverage delta.

**Design question:** Which repo instruction prevents agents from inventing nonexistent internal APIs?

## Worked walkthrough

### Review the evidence left by a coding agent

A developer asks for a recovery fix to a synthetic checkpoint bug. Write a brief with the failing replay, the expected final result, the files that matter, and the constraints that already apply. Repository instructions provide standing rules. A reusable skill can describe the specific sequence for reproducing the crash and checking for duplicate effects.

A completion statement from the assistant is an assertion to verify. Read the diff, run the tests, and confirm the test actually reproduces the old bug before accepting the fix. If parallel reviewers investigate different issues, let them return separate findings tied to the same revision. Integrate and retest one reviewed patch so that the final evidence refers to what will ship.

Use a narrow test case: one request, one simulated interruption, one replay, and one final record. Include an ordinary successful request as a control. This gives a reviewer evidence about the actual recovery behavior without requiring a large agent workflow.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
REPO_RULES = ["run tests before commit", "use internal SDK docs", "no new deps without ADR"]
task = "add checkpoint resume"
checklist = [rule for rule in REPO_RULES]
print({"task": task, "agent_checklist": checklist})
```

## Engineering practice

Write a brief for a synthetic checkpoint bug. Include the file boundary, failing replay, allowed changes, and expected evidence from the review.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/09-ai-software-and-product-engineering.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 9.3](../../labs/0903-ai-native-development-workflow.md) for the local commands and test scaffold.

## Knowledge check

1. A repository rule says run tests. What else would a resume-verification skill need?
2. Why examine the diff even if the coding assistant reports success?
3. What local case should a checkpoint change replay?

??? question "Answer guidance"
    1. Define the shutdown point, commands, expected state, and duplicate-effect check.
    2. The test run may omit a case and the patch may include unintended changes.
    3. Simulate interruption after a completed step, resume from persisted state, and verify the result appears once.

## Failure clinic

**Diagnosis exercise:** Why examine the diff even if the coding assistant reports success?

??? question "Diagnosis guidance"
    The test run may omit a case and the patch may include unintended changes.

## Evidence and further study

- Repository contribution and test documentation
- Architecture Decision Record guidance and product experiment literature

## Continue

[← Specification-Driven Development](02-specification-driven-development.md) · [Course outline](index.md#course-outline){ .study-overview } · [Testing AI Systems →](04-testing-ai-systems.md)
{: .study-directions .study-directions--footer }
