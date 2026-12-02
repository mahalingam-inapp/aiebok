# Lab 9.6 — Experiments, Adoption, and Value

## Objective

Begin with 15% time savings. Run the release gate with one clean result and one with a missed approval rate above the allowed limit. Record the decision and explain whether your time estimate includes review.

## Prerequisites

Book [AI Software and Product Engineering](../books/09-ai-software-and-product-engineering/index.md), chapter 6.

## Run

```bash
python labs/0906-experiments-adoption-and-value/main.py
python -m pytest labs/0906-experiments-adoption-and-value/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. Median task time falls but missed approvals rise. Does the pilot meet a no-missed-approvals guardrail?
2. What comparison exposes whether review time simply moved to a different team?
3. Which result would support a limited expansion?

??? question "Answer guidance"
    1. No. The guardrail blocks expansion.
    2. Include verification, rework, and handoff time for all participating roles.
    3. Show verified gains within the tested workload while every required guardrail passes.
