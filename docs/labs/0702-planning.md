# Lab 7.2 — Planning

## Objective

Run the plan verifier with the steps in order, then swap two dependent steps. Add a missing-source test and record which condition prevents execution.

## Prerequisites

Book [Reasoning and Tool Use](../books/07-reasoning-and-tool-use/index.md), chapter 2.

## Run

```bash
python labs/0702-planning/main.py
python -m pytest labs/0702-planning/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. A plan reads a policy, checks its version, then compares it. Is a complete list of all three steps sufficient?
2. What defect does swapping the comparison and the version check introduce?
3. What if execution discovers that the policy cannot be read?

??? question "Answer guidance"
    1. No. The order and prerequisites must be valid.
    2. Comparison uses evidence whose version has yet to be verified.
    3. Stop, ask for authorized evidence, or replan around a permitted source.
