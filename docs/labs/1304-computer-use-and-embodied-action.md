# Lab 13.4 — Computer Use and Embodied Action

## Objective

On a mock interface, specify a reversible preview and a state-changing confirmation. Show what information an approver sees and when an interrupted effect can be retried.

## Prerequisites

Book [Multimodal and Frontier Systems](../books/13-multimodal-and-frontier-systems/index.md), chapter 4.

## Run

```bash
python labs/1304-computer-use-and-embodied-action/main.py
python -m pytest labs/1304-computer-use-and-embodied-action/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. A confirmation screen moves after a UI redesign. Should a dry-run harness replay saved coordinates?
2. What should happen before a synthetic confirmation would change state?
3. How can recovery avoid repeating an already completed action?

??? question "Answer guidance"
    1. No. Resolve the intended control again using its label or structure and verify the page.
    2. Show the target and proposed action, require explicit approval, and record the outcome.
    3. Inspect the resulting state or use a durable idempotency key before retrying.
