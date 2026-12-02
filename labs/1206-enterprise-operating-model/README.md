# Lab 12.6 — Enterprise Operating Model

## Objective

Write a service catalog entry for the shared gateway. Name the owner for outages and the owner for evaluating a new team's use case.

## Prerequisites

- Book 12: Cloud and Enterprise AI Architecture, chapter 6
- Python 3.10+

## Time estimate

45–60 minutes

## Run

```bash
python main.py
python -m pytest test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../../docs/getting-started/spec-driven-workflow.md).


## Check your understanding

1. Who should own the shared gateway's availability in the example operating model?
2. Who decides whether a team's output quality meets its use case?
3. What would let a new team adopt the platform without guessing?

??? question "Answer guidance"
    1. The platform team.
    2. The product team owns use-case evaluation, subject to required governance approval.
    3. Publish access steps, responsibilities, support coverage, limits, costs, and an escalation contact.
