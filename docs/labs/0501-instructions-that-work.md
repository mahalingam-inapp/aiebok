# Lab 5.1 — Instructions That Work

## Objective

Compare the two prompts on one answerable policy question and one question with no supporting source. Write the expected source or abstention before asking a model or simulating the response.

## Prerequisites

Book [Prompt and Context Engineering](../books/05-prompt-and-context-engineering/index.md), chapter 1.

## Run

```bash
python labs/0501-instructions-that-work/main.py
python -m pytest labs/0501-instructions-that-work/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. The long prompt contains an instruction to abstain. Does checking that phrase establish that the model obeys it?
2. What missing-evidence example would you add?
3. How would you isolate the effect of adding one example to the prompt?

??? question "Answer guidance"
    1. No. It only verifies that the instruction is present.
    2. Ask about a policy absent from the supplied records and expect an explicit unknown or a handoff without an invented citation.
    3. Run both prompt versions with the same model, settings, inputs, and scorer.
