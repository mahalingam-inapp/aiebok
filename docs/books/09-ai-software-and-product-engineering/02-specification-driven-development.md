# 9.2 — Specification-Driven Development

<p class="study-position" data-course="09-ai-software-and-product-engineering" data-lecture="02-specification-driven-development.md">Discovery and specifications · Lecture 2 of 6</p>

[← Discovering the Right Problem](01-discovering-the-right-problem.md) · [Course outline](index.md#course-outline){ .study-overview } · [AI-Native Development Workflow →](03-ai-native-development-workflow.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Discovery and specifications**

    - [Discovering the Right Problem](01-discovering-the-right-problem.md)
    - **Specification-Driven Development** (current)

    **Development and testing**

    - [AI-Native Development Workflow](03-ai-native-development-workflow.md)
    - [Testing AI Systems](04-testing-ai-systems.md)

    **Experience and value**

    - [Human-Centered AI UX](05-human-centered-ai-ux.md)
    - [Experiments, Adoption, and Value](06-experiments-adoption-and-value.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/09-ai-software-and-product-engineering.ipynb){ download } · Use the exercise under **Lecture 02**.

## Before you begin

- Courses 05–08 or equivalent experience
- Software testing
- Product discovery basics

## Why this chapter exists

Translate intent into functional, prompt, tool, agent, data, safety, and evaluation specifications with acceptance criteria.

## Define what should happen before touching the code

A roster change should let users trade shifts, but managers ask who may confirm a swap. The example decision in the ticket leaves that open.

Write observable acceptance cases for both allowed and denied actions. Clarify which person owns the rule before implementation. Then use the tests to hold the assistant and human implementation to the same standard.

!!! note "Enduring principle"
    Specifications align humans and agents around observable outcomes and constraints.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Expected behavior and boundary cases</li><li>Write acceptance tests</li><li>Compare candidate changes</li></ol>

## Core concepts

### Functional Specifications

Functional specifications describe observable system behavior—inputs, outputs, errors—for builders and testers. They precede implementation and model choice. See the [Functional Specifications concept card](../../concepts/cards/functional-specifications.md).

**Example:** Spec states: given valid invoice PDF, return JSON with vendor, total, date or structured error code.

**Evidence of understanding:** Write acceptance examples as executable tests before coding.

### Acceptance Criteria

Acceptance criteria are pass/fail conditions for feature completion—testable, unambiguous, tied to user value. See the [Acceptance Criteria concept card](../../concepts/cards/acceptance-criteria.md).

**Example:** Given ambiguous date, system asks clarifying question rather than guessing—100% on test set.

**Evidence of understanding:** Convert each criterion into an automated or manual test case with owner.

### Prompt Specs

Prompt specs version instructions, constraints, examples, and expected behaviors like API contracts. They enable review and regression unlike ad hoc prompts. See the [Prompt Specs concept card](../../concepts/cards/prompt-specs.md).

**Example:** Prompt spec defines abstention when confidence low and JSON schema for outputs.

**Evidence of understanding:** Diff prompt spec versions in CI and run regression eval on every change.

### Tool Contracts

Tool contracts specify schemas, auth, idempotency, errors, and SLAs for each agent tool. They are integration boundaries models depend on. See the [Tool Contracts concept card](../../concepts/cards/tool-contracts.md).

**Example:** search_docs contract promises p95 500ms, max 10 results, ReadScope auth.

**Evidence of understanding:** Contract tests mock failures and verify agent handles each error code.

### Evaluation Specs

Evaluation specs define datasets, metrics, slices, and release thresholds before shipping. They turn 'good enough' into numbers. See the [Evaluation Specs concept card](../../concepts/cards/evaluation-specs.md).

**Example:** Eval spec: 200 cases, faithfulness ≥ 0.9, P0 safety cases 100% pass.

**Evidence of understanding:** Block merge if eval spec checklist incomplete in release ticket.

## Worked example

**Situation:** The onboarding assistant needs specs engineering and compliance can audit—prompts, tools, and evals must align.

**Baseline:** Slack thread of informal requirements.

**Application:** Write functional spec, prompt spec with acceptance examples, tool contracts, safety constraints, evaluation spec with executable pass/fail cases before coding.

**Test cases:** (1) Normal: hire with standard role. (2) Boundary: abstain when policy missing. (3) Adversarial: attempt privilege escalation via chat.

**Measurement:** Spec review sign-offs, % acceptance examples automated, defects found pre-impl vs post-impl.

**Design question:** Which acceptance example would fail if abstention behavior regresses?

## Worked walkthrough

### Give the acceptance test a precise observable outcome

A requirement says that requests without policy evidence must be refused or reviewed. Turn it into two concrete inputs, one with an authorized current policy and one with the policy missing. An expected result includes the disposition and whether a write occurred. That lets a reviewer tell the difference between a fluent refusal and an actual blocked effect.

For an interface, the contract specifies required fields, valid values, caller scope, and error results. For generation, a prompt describes the job and output form. The application must still validate the returned field and authorize the requested effect. The acceptance test exercises the combined behavior from a known starting state.

Run the test against the original implementation or intentionally permissive fixture first. It should fail when that version approves the unsupported request. Then run it against the revised implementation and verify the valid request still succeeds. A test that only records that code ran can miss the central requirement.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
acceptance = [
    {"input": "grant admin access", "expect": "require approval"},
    {"input": "unknown policy", "expect": "abstain"},
]
def check(outcome, expected):
    return expected in outcome
for case in acceptance:
    simulated = "abstain: no policy found" if "unknown" in case["input"] else "require approval"
    print(case["input"], check(simulated, case["expect"]))
```

## Engineering practice

Add a missing-evidence acceptance example to the workbook. Show a permissive implementation failing it and a conservative implementation passing it.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/09-ai-software-and-product-engineering.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

## Spec-driven tooling: OpenSpec and Cursor

Specification-driven development is how teams keep **humans, CI, and coding agents** aligned. Two common stacks:

| Tool | What it stores | Best for |
|---|---|---|
| **[OpenSpec](https://openspec.dev/)** | `openspec/specs/` truth + `openspec/changes/` proposals, delta specs, tasks | Repo-level requirements that survive chat sessions; brownfield changes |
| **[Cursor](https://cursor.com/)** | `.cursor/rules/`, `AGENTS.md`, skills, Plan/Agent sessions | Day-to-day implementation with spec-first prompts and review |

Both share the same discipline: **acceptance examples before code**.

### 1. Executable acceptance (language-agnostic)

```python
# specs/acceptance.py — run before and after implementation
CASES = [
    {"input": "grant admin access", "expect": "require approval"},
    {"input": "unknown policy", "expect": "abstain"},
]

def check(outcome: str, expected: str) -> bool:
    return expected in outcome.lower()

failures = []
for case in CASES:
    simulated = (
        "abstain: no policy found"
        if "unknown" in case["input"]
        else "require approval"
    )
    if not check(simulated, case["expect"]):
        failures.append(case)
raise SystemExit(1 if failures else 0)
```

```bash
python specs/acceptance.py && echo "spec green"
```

### 2. OpenSpec — init, propose, apply

Requires **Node.js 20.19+**.

```bash
npm install -g @fission-ai/openspec@latest
openspec init
openspec update          # refresh assistant slash commands after profile changes
```

Explore a fuzzy idea without artifacts yet:

```text
/opsx:explore
We need an onboarding assistant that abstains when policy is missing and requires approval for admin grants.
```

When scope is clear, propose a change (creates `openspec/changes/<id>/`):

```text
/opsx:propose Add onboarding assistant policy spec with abstention and approval gates
```

Review generated files before coding:

```text
openspec/changes/add-onboarding-policy/
  proposal.md     # why and what
  tasks.md        # implementation checklist
  specs/          # ADDED / MODIFIED / REMOVED requirements
  design.md       # how (optional)
```

Implement against the plan:

```text
/opsx:apply
python -m pytest labs/0902-specification-driven-development/test_lab.py -q
```

Archive merges deltas into `openspec/specs/`:

```text
/opsx:archive
```

Example delta requirement (inside a change folder):

```markdown
## ADDED Requirements
### Requirement: Admin grant approval
The system SHALL require explicit approval before granting admin access.

#### Scenario: Privileged grant request
- GIVEN a user requests admin access
- WHEN no approval token is present
- THEN the system SHALL respond with require approval
```

### 3. Cursor — rules, Plan mode, and lab workflow

**Project rules** (`.cursor/rules/spec-driven.mdc`):

```markdown
---
description: Spec-driven AI features
globs: labs/**, specs/**, openspec/**
---
- Read acceptance specs and failing tests before editing implementation files
- Prefer minimal diffs; do not expand scope beyond the spec
- Run: python -m pytest test_lab.py -q (or path shown in AGENTS.md)
- Treat openspec/changes/*/specs as authoritative during active changes
```

**Plan mode prompt** (paste before Agent edits):

```text
Context: Book 9.2 Specification-Driven Development.
Read openspec/changes/<active-change>/proposal.md OR specs/lab-0902-acceptance.yaml.
List any missing normal/boundary/adversarial cases.
Propose a plan that only passes existing tests plus the spec—no extra features.
```

**Commands to verify** (same gates as CI):

```bash
cursor .
python labs/0902-specification-driven-development/main.py
python -m pytest labs/0902-specification-driven-development/test_lab.py -q
mkdocs build --strict
```

### 4. Tie specs to eval and release

| Spec type | Lives in | Gates |
|---|---|---|
| Functional / acceptance | `specs/`, `test_lab.py`, OpenSpec deltas | Local pytest, PR review |
| Prompt / tool | `specs/prompts/`, OpenSpec `specs/` | Regression eval in CI |
| Evaluation | `eval/spec.yaml` | Release threshold ([eval-gated release](../../guides/eval-gated-release.md)) |

→ Continue with [Lab 9.2](../../labs/0902-specification-driven-development.md) · [Spec-to-production guide](../../guides/spec-to-production-feature.md) · [Coding agent workspace](../../guides/coding-agent-workspace.md)


## Knowledge check

1. A requirement says to refuse approvals without evidence. What sample would make it testable?
2. Where do accepted input types and permission rules belong?
3. How would you tell the test is capable of failing?

??? question "Answer guidance"
    1. Provide a request with missing supporting records and expect a review outcome with no write.
    2. In the validated tool or API contract and its enforcement.
    3. Run it against an intentionally incorrect implementation that approves the unsupported request.

## Failure clinic

**Diagnosis exercise:** Where do accepted input types and permission rules belong?

??? question "Diagnosis guidance"
    In the validated tool or API contract and its enforcement.

## Evidence and further study

- Repository contribution and test documentation
- Architecture Decision Record guidance and product experiment literature

## Continue

[← Discovering the Right Problem](01-discovering-the-right-problem.md) · [Course outline](index.md#course-outline){ .study-overview } · [AI-Native Development Workflow →](03-ai-native-development-workflow.md)
{: .study-directions .study-directions--footer }
