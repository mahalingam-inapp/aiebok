# AI-Native Development Workflow

**Lesson ID:** `10-ai-software-engineering-03`

## Objective

Organize repositories, instructions, skills, context files, branches, reviews, tests, and coding-agent collaboration.

## Read

- Primary: [AI-Native Development Workflow](../books/09-ai-software-and-product-engineering/03-ai-native-development-workflow.md)

## Core concepts

- [repo instructions](../concepts/cards/repo-instructions.md)
- [skills](../concepts/cards/skills.md)
- [context files](../concepts/cards/context-files.md)

## Exercise

Write a brief for a synthetic checkpoint bug. Include the file boundary, failing replay, allowed changes, and expected evidence from the review.

## Practice

- [Run the matching lab](../labs/0903-ai-native-development-workflow.md).

## Check yourself

1. A repository rule says run tests. What else would a resume-verification skill need?
2. Why examine the diff even if the coding assistant reports success?
3. What local case should a checkpoint change replay?

??? question "Answer guidance"
    1. Define the shutdown point, commands, expected state, and duplicate-effect check.
    2. The test run may omit a case and the patch may include unintended changes.
    3. Simulate interruption after a completed step, resume from persisted state, and verify the result appears once.
