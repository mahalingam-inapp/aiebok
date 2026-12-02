# Coding Agent Delivery Practicum

Project practicum · 2 sections · 4 lectures · 3–4 hours, plus the project

Use Codex, Cursor, OpenCode, or Claude Code to implement and review the same workflow contract.

[Start the first lecture](01-turn-acceptance-cases-into-an-agent-implementation-brief.md){ .md-button .md-button--primary .study-start data-course="coding-agent-delivery" }

## Practice case · One intake change, one reviewable patch

Nisha gives the coding team the same intake fixtures used by the visual team. They want to compare agent-assisted implementation styles without changing the acceptance contract or sending anything to a rider.

This fictional case continues through the lectures.

## Entry prerequisites

Comfort reading Python and using Git. Take Visual Workflow Automation first if the intake case is new.

## Course outline

### Specify and review a bounded change

- [01 · Turn acceptance cases into an agent implementation brief](01-turn-acceptance-cases-into-an-agent-implementation-brief.md){ .study-lecture data-lecture="01-turn-acceptance-cases-into-an-agent-implementation-brief.md" } — Give an agent a narrow change with observable expected behavior and permitted scope.
- [02 · Use instructions, skills, and scoped tools](02-use-instructions-skills-and-scoped-tools.md){ .study-lecture data-lecture="02-use-instructions-skills-and-scoped-tools.md" } — Separate durable repository instructions, reusable checks, and per-task permissions.

### Coordinate work and verify delivery

- [03 · Delegate independent reviews and integrate one tested change](03-delegate-independent-reviews-and-integrate-one-tested-change.md){ .study-lecture data-lecture="03-delegate-independent-reviews-and-integrate-one-tested-change.md" } — Use read-only review roles or separate worktrees with a common acceptance contract.
- [04 · Compare traces, regression evidence, and rollback](04-compare-traces-regression-evidence-and-rollback.md){ .study-lecture data-lecture="04-compare-traces-regression-evidence-and-rollback.md" } — Produce a release record tied to a fixed revision, a test report, and an operator decision.

## Workbook

[Download the workbook](../../assets/notebooks/coding-agent-delivery.ipynb){ download }. Run the exercises in lecture order using the bundled sample data. Each lecture includes checks and a suggested variation.

## Course project

### Start here

Start from the workbook's event route and acceptance cases. Gather results for a routine request, an urgent request, a duplicate, and a malformed input. Tie the review record to the exact patch that passed.

### What to submit

Submit a spec, a small reviewed implementation or patch, a reusable verification skill, and a recorded acceptance check.

### How to check your work

Show the baseline and the changed case, the reviewed revision, and an isolated workflow for any parallel reviewers. The tests must cover a malformed event and a duplicate.

## Further study

- [Codex, Cursor, OpenCode and Claude Code guides](../../guides/coding-agents/index.md)
- [Visual workflow tools](../../guides/workflow-automation/index.md)

[All courses](../index.md) · [Learning paths](../../getting-started/learning-paths/index.md)
