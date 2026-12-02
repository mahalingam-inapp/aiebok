# Lab 10.2 — Metrics and Human Judgment

## Objective

Apply a small rubric to four paired reviews. Calculate raw agreement and write one clarified rule that resolves an actual disagreement.

## Prerequisites

Book [Evaluation, Safety, and Governance](../books/10-evaluation-safety-and-governance/index.md), chapter 2.

## Run

```bash
python labs/1002-metrics-and-human-judgment/main.py
python -m pytest labs/1002-metrics-and-human-judgment/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. Two reviewers agree on two out of four independent ratings. What raw agreement should you report?
2. Does that alone tell you their labels are correct?
3. What would you do before using the rubric as a release gate?

??? question "Answer guidance"
    1. 50%. Report the sample size.
    2. No. Both may interpret the rule incorrectly, and raw agreement depends on label frequency.
    3. Resolve disagreements against reference evidence, revise the rubric, and retest on fresh cases.
