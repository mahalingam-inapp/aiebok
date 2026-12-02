# Lab 5.2 — Structured Generation

## Objective

Run the validator against a valid response, invalid JSON, and a wrong field type. Add a valid value with a wrong source and identify the separate factual check it needs.

## Prerequisites

Book [Prompt and Context Engineering](../books/05-prompt-and-context-engineering/index.md), chapter 2.

## Run

```bash
python labs/0502-structured-generation/main.py
python -m pytest labs/0502-structured-generation/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. A response is valid JSON but gives a date as a list. Which check catches it?
2. The date is a string but conflicts with the policy. Which check catches that?
3. What should happen when a bounded repair cannot produce a valid result?

??? question "Answer guidance"
    1. Validate against the output schema.
    2. Compare the parsed value with the authoritative policy. A type check cannot establish factual support.
    3. Return a failure or review outcome and avoid applying the invalid response.
