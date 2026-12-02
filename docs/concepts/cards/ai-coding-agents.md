# Ai Coding Agents

## Core explanation

AI coding agents autonomously edit repositories given goals, tools, and constraints. They amplify throughput but require specs, tests, and human review.

## Example

Agent implements feature branch with tests; human reviews diff before merge.

## Check your understanding

Track defect density and review time per agent-generated PR versus human-only.

## When to use

Use when tasks require multi-step decisions, tool use, or recovery across variable inputs.

## Limits

Skip when a deterministic workflow with fixed steps is clearer and safer.

## Common failure modes

- Runaway loops without step or cost limits
- Tool calls with excessive privilege
- Lost state after partial failures


## Related concepts

- [Code Review](../../concepts/cards/code-review.md)
- [Context Files](../../concepts/cards/context-files.md)
- [Repo Instructions](../../concepts/cards/repo-instructions.md)
- [Skills](../../concepts/cards/skills.md)

## Related chapters

- [03 Ai Native Development Workflow](../../books/09-ai-software-and-product-engineering/03-ai-native-development-workflow.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
