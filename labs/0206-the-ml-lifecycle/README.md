# Lab 2.6 — The ML Lifecycle

## Objective

Run the complete and incomplete records. Add a record with debt missing, then check the reported field. Explain why one bad request may call for a hold while a sudden rise in invalid records may justify rollback.

## Prerequisites

- Book 2: Machine Learning Systems, chapter 6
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

1. The candidate starts returning null income values after a schema change. What signal can you inspect before final labels arrive?
2. The previous model is available but expects the old feature schema. What has to roll back with it?
3. Which evidence would justify trying again?

??? question "Answer guidance"
    1. Compare null rates and schema validation failures with the prior release.
    2. Restore the compatible feature pipeline or deploy a verified adapter along with the model.
    3. Replay representative requests end to end with the compatible versions and confirm the null spike is gone.
