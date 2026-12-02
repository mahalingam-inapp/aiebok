# Lab 7.3 — Verification and Critique

## Objective

Add a third candidate with a high quality score but an unsupported citation. Confirm that the verifier excludes it before sorting by quality.

## Prerequisites

Book [Reasoning and Tool Use](../books/07-reasoning-and-tool-use/index.md), chapter 3.

## Run

```bash
python labs/0703-verification-and-critique/main.py
python -m pytest labs/0703-verification-and-critique/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. A fluent candidate scores 0.9 but cites the wrong passage. A 0.7 candidate cites the right passage. What should a hard citation gate do?
2. Why are three repeated copies of the same unsupported claim weak evidence?
3. What must a verifier see to test the citation?

??? question "Answer guidance"
    1. Reject the 0.9 candidate. The 0.7 candidate is eligible if it passes the remaining checks.
    2. Agreement does not add independent evidence when the same mistake recurs.
    3. The claim, a precise reference, and the actual source text or a trusted evaluation label.
