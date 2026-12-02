# Lab 7.4 — Tools as Capability Boundaries

## Objective

Replay the read-only search tool with a valid string, a blank string, and a list. Record where shape validation rejects a case and describe the separate access check.

## Prerequisites

Book [Reasoning and Tool Use](../books/07-reasoning-and-tool-use/index.md), chapter 4.

## Run

```bash
python labs/0704-tools-as-capability-boundaries/main.py
python -m pytest labs/0704-tools-as-capability-boundaries/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. The search tool needs a nonempty query string. What should happen to a blank or missing value?
2. If the query is valid but the user lacks access, does passing validation allow the call?
3. How do you prevent a stalled tool from consuming the entire workflow deadline?

??? question "Answer guidance"
    1. Return a validation error before searching.
    2. No. Validate input shape and enforce the permission separately.
    3. Set a per-call timeout and a total deadline. Return a bounded failure or handoff when the budget is exhausted.
