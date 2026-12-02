# Lab 8.3 — Agent Memory and Recovery

## Objective

Copy the example checkpoint and simulate a crash after a successful write. Replay using a stable request key and record how many destination records exist.

## Prerequisites

Book [Agent Systems](../books/08-agent-systems/index.md), chapter 3.

## Run

```bash
python labs/0803-agent-memory-and-recovery/main.py
python -m pytest labs/0803-agent-memory-and-recovery/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. A job crashes after a request was sent. Does an unmarked checkpoint prove the request had no effect?
2. How can the worker resume without issuing a second effect?
3. When might an explicit compensating action be needed?

??? question "Answer guidance"
    1. No. The destination may already have completed it.
    2. Query the destination or reuse a durable idempotency key.
    3. When a completed step must be reversed after a later failure and reversal is safe and authorized.
