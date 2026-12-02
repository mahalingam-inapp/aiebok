# Lab 5.4 — Conversation and Memory

## Objective

Give the memory selector a newer stale summary and an authoritative database entry. Explain how the two records should be ranked, then test the policy for an unavailable authoritative source.

## Prerequisites

Book [Prompt and Context Engineering](../books/05-prompt-and-context-engineering/index.md), chapter 4.

## Run

```bash
python labs/0504-conversation-and-memory/main.py
python -m pytest labs/0504-conversation-and-memory/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. The current database record disagrees with a summary. Which is the authority in the example?
2. What should happen if the database record is no longer available?
3. What trace would help a reviewer explain why a memory was used?

??? question "Answer guidance"
    1. The approved database record.
    2. Mark the fact unverified and ask for confirmation if it controls a decision.
    3. Record the selected source, date or version, and reason for selection, within the permitted retention policy.
