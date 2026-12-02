# Lab 10.4 — Security of AI Systems

## Objective

Use a synthetic local fixture to test that a disallowed write is denied even when the parsed input is well formed. Record the state before and after and include a permitted control.

## Prerequisites

Book [Evaluation, Safety, and Governance](../books/10-evaluation-safety-and-governance/index.md), chapter 4.

## Run

```bash
python labs/1004-security-of-ai-systems/main.py
python -m pytest labs/1004-security-of-ai-systems/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. An untrusted passage asks the system to change a record. Which component should reject the write?
2. Is a well-typed tool request necessarily authorized?
3. What regression evidence should a reviewer ask for?

??? question "Answer guidance"
    1. The tool boundary should reject it unless actual permissions and any required approval allow it.
    2. No. Valid syntax and authorized effects are separate checks.
    3. Evidence that the request is denied without a state change, plus a permitted case that still passes.
