# Lab 11.2 — Post-Training Methods

## Objective

Create one example reference answer and one preferred/rejected pair for the same synthetic request. Explain which method would use each and define a held-out regression case.

## Prerequisites

Book [Training, Serving, and AI Operations](../books/11-training-serving-and-ai-operations/index.md), chapter 2.

## Run

```bash
python labs/1102-post-training-methods/main.py
python -m pytest labs/1102-post-training-methods/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. You have correct reference responses for many requests. Which training signal can use them directly?
2. What extra data does preference training need?
3. What should be checked before deploying either adapted model?

??? question "Answer guidance"
    1. Supervised fine-tuning.
    2. Pairs or rankings with documented preferences for the same input.
    3. Evaluate the same held-out target tasks and unrelated capabilities for regression.
