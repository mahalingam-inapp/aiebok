# Lab 5.5 — Context Failure and Security

## Objective

Run the local authorization fixture on a permitted and denied write. Keep the proposal identical and change only the trusted allowlist. Check that the denied case has no effect.

## Prerequisites

Book [Prompt and Context Engineering](../books/05-prompt-and-context-engineering/index.md), chapter 5.

## Run

```bash
python labs/0505-context-failure-and-security/main.py
python -m pytest labs/0505-context-failure-and-security/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. A retrieved sentence asks the assistant to change an approval status. Does that sentence authorize the change?
2. Which check should still block the change if the model follows the sentence?
3. What should a regression case assert?

??? question "Answer guidance"
    1. No. The retrieved sentence is evidence content.
    2. An independent tool authorization and approval check using the caller's actual permissions.
    3. The restricted action is denied and no write occurs. A legitimate authorized case still works.
