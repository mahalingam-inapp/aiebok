# Lab 9.3 — AI-Native Development Workflow

## Objective

Write a brief for a synthetic checkpoint bug. Include the file boundary, failing replay, allowed changes, and expected evidence from the review.

## Prerequisites

- Book 9: AI Software and Product Engineering, chapter 3
- Python 3.10+

## Time estimate

45–60 minutes

## Run

```bash
python main.py
python -m pytest test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../../docs/getting-started/spec-driven-workflow.md).


## Check your understanding

1. A repository rule says run tests. What else would a resume-verification skill need?
2. Why examine the diff even if the coding assistant reports success?
3. What local case should a checkpoint change replay?

??? question "Answer guidance"
    1. Define the shutdown point, commands, expected state, and duplicate-effect check.
    2. The test run may omit a case and the patch may include unintended changes.
    3. Simulate interruption after a completed step, resume from persisted state, and verify the result appears once.
