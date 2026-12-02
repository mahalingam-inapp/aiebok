# Lab 10.6 — Governance and Assurance

## Objective

Make a release record for a fictional revision. Remove the rollback plan from the evidence packet, then state who can review it and what the missing plan must prove.

## Prerequisites

Book [Evaluation, Safety, and Governance](../books/10-evaluation-safety-and-governance/index.md), chapter 6.

## Run

```bash
python labs/1006-governance-and-assurance/main.py
python -m pytest labs/1006-governance-and-assurance/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. A release packet has a model card and an evaluation report but no rollback plan. Does it meet the example rule?
2. Why retain the model and configuration revisions with the approval?
3. What should a reviewer document when declining approval?

??? question "Answer guidance"
    1. No. All three items are required in the fixture.
    2. They identify the exact behavior reviewed and provide an audit trail.
    3. Name the missing evidence, accountable owner, and conditions for another review.
