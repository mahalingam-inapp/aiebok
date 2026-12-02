# Lab 9.4 — Testing AI Systems

## Objective

Write an exact test for the output schema and a separate scenario test for a missing fact. Show which check catches a plausible unsupported answer.

## Prerequisites

Book [AI Software and Product Engineering](../books/09-ai-software-and-product-engineering/index.md), chapter 4.

## Run

```bash
python labs/0904-testing-ai-systems/main.py
python -m pytest labs/0904-testing-ai-systems/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. What test catches a parser accepting a required field of the wrong type?
2. Which test reveals a fluent answer when the expected outcome is abstention?
3. How should a release handle one failed critical case despite a high aggregate score?

??? question "Answer guidance"
    1. Use an exact schema or contract assertion.
    2. Replay an end-to-end case with missing evidence and score the response against the abstention rule.
    3. Hold if critical cases must all pass, and record the failing case and the revision.
