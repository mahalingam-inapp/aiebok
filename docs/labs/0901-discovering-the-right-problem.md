# Lab 9.1 — Discovering the Right Problem

## Objective

Draw the existing onboarding process and identify where the delay occurs. Compare a checklist and an assistant using time to verified access and missed approvals.

## Prerequisites

Book [AI Software and Product Engineering](../books/09-ai-software-and-product-engineering/index.md), chapter 1.

## Run

```bash
python labs/0901-discovering-the-right-problem/main.py
python -m pytest labs/0901-discovering-the-right-problem/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. New hires wait 6.5 hours for onboarding. What else do you need to establish before building?
2. What would you measure for a checklist with a human verifier?
3. What guardrail distinguishes faster onboarding from missing checks?

??? question "Answer guidance"
    1. Identify the delayed step, who owns it, and what causes the wait.
    2. Time to productive access, including the verifier's work.
    3. Count required approvals or provisioning checks that are missing at completion.
