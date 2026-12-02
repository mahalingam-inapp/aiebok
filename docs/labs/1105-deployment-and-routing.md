# Lab 11.5 — Deployment and Routing

## Objective

Write two routes for a synthetic request. Mark the hosted route prohibited for one data class and test that it cannot be selected even when it is cheaper.

## Prerequisites

Book [Training, Serving, and AI Operations](../books/11-training-serving-and-ai-operations/index.md), chapter 5.

## Run

```bash
python labs/1105-deployment-and-routing/main.py
python -m pytest labs/1105-deployment-and-routing/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. The hosted route is unavailable. What must be true before sending the same request to a fallback?
2. When would a manual route be acceptable?
3. How would you verify a rollback?

??? question "Answer guidance"
    1. The fallback must satisfy the request's data, authorization, and minimum quality rules.
    2. When the workflow can wait and an accountable reviewer can provide service within the allowed time.
    3. Pin the earlier revision and replay a known request through the actual release path.
