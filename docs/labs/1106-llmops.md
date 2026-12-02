# Lab 11.6 — LLMOps

## Objective

Replay the rollback example at two candidate scores. Record the selected version, the gate result, and the request you would use to verify recovery.

## Prerequisites

Book [Training, Serving, and AI Operations](../books/11-training-serving-and-ai-operations/index.md), chapter 6.

## Run

```bash
python labs/1106-llmops/main.py
python -m pytest labs/1106-llmops/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. Candidate quality falls six points in the example. What action does the fixture take?
2. Which fields help explain the rollback without storing full request content?
3. Which request would you replay after restoring the previous version?

??? question "Answer guidance"
    1. It rolls back.
    2. Use approved identifiers, configuration versions, latency, and failure stages.
    3. Replay the failed case and a routine case to check both recovery and ordinary service.
