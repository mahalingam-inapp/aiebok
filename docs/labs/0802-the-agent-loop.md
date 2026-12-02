# Lab 8.2 — The Agent Loop

## Objective

Run the loop with its original budget and then with a smaller budget. Make the completion status distinguish goal reached from budget spent.

## Prerequisites

Book [Agent Systems](../books/08-agent-systems/index.md), chapter 2.

## Run

```bash
python labs/0802-the-agent-loop/main.py
python -m pytest labs/0802-the-agent-loop/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. The loop has budget three. May it take a fourth action after three failures?
2. A tool denies an action because approval is missing. When is retry appropriate?
3. Which fields let an operator distinguish success from budget exhaustion?

??? question "Answer guidance"
    1. No. End with a resource-limit result and a fallback.
    2. Only when the missing approval has been supplied and verified.
    3. Record the goal status, the number of attempts, and a distinct termination reason.
