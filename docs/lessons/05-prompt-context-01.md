# Instructions That Work

**Lesson ID:** `05-prompt-context-01`

## Objective

Write clear tasks, roles, constraints, examples, delimiters, and success criteria while avoiding unnecessary prompt folklore.

## Read

- Primary: [Instructions That Work](../books/05-prompt-and-context-engineering/01-instructions-that-work.md)

## Core concepts

- [instruction hierarchy](../concepts/cards/instruction-hierarchy.md)
- [roles](../concepts/cards/roles.md)
- [few-shot examples](../concepts/cards/few-shot-examples.md)

## Exercise

Compare the two prompts on one answerable policy question and one question with no supporting source. Write the expected source or abstention before asking a model or simulating the response.

## Practice

- [Run the matching lab](../labs/0501-instructions-that-work.md).

## Check yourself

1. The long prompt contains an instruction to abstain. Does checking that phrase establish that the model obeys it?
2. What missing-evidence example would you add?
3. How would you isolate the effect of adding one example to the prompt?

??? question "Answer guidance"
    1. No. It only verifies that the instruction is present.
    2. Ask about a policy absent from the supplied records and expect an explicit unknown or a handoff without an invented citation.
    3. Run both prompt versions with the same model, settings, inputs, and scorer.
