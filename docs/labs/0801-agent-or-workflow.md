# Lab 8.1 — Agent or Workflow?

## Objective

Write a state table for the example workflow with a pause branch for a failed service. Give one concrete observation that would require changing the plan after recovery.

## Prerequisites

Book [Agent Systems](../books/08-agent-systems/index.md), chapter 1.

## Run

```bash
python labs/0801-agent-or-workflow/main.py
python -m pytest labs/0801-agent-or-workflow/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. An onboarding workflow has three known steps. Where would you start?
2. A required account service is down. What does a useful pause record?
3. What justifies adding dynamic planning?

??? question "Answer guidance"
    1. Start with a fixed workflow and explicit branches.
    2. The next step, what succeeded, and who may resume it.
    3. Evidence that valid cases require changing the order or choosing among tools beyond the scripted branches.
