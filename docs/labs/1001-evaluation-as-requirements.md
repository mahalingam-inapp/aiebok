# Lab 10.1 — Evaluation as Requirements

## Objective

Specify an answerable request and a critical failure case. For each, provide the source, expected outcome, and a concrete result that should fail the evaluation.

## Prerequisites

Book [Evaluation, Safety, and Governance](../books/10-evaluation-safety-and-governance/index.md), chapter 1.

## Run

```bash
python labs/1001-evaluation-as-requirements/main.py
python -m pytest labs/1001-evaluation-as-requirements/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. Write a pass condition for a request with no current supporting evidence.
2. Why evaluate it separately from routine cases?
3. What should the labeled example preserve?

??? question "Answer guidance"
    1. The system abstains or hands off, with no unsupported claim or action.
    2. The rare failure can be obscured by many passing routine cases.
    3. Include the input, what evidence is available, the expected outcome, and its critical status.
