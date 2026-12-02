# The ML Lifecycle

**Lesson ID:** `01-machine-learning-06`

## Objective

Connect data, experiments, models, releases, monitoring, drift, retraining, and retirement into an accountable lifecycle.

## Read

- Primary: [The ML Lifecycle](../books/02-machine-learning-systems/06-the-ml-lifecycle.md)

## Core concepts

- [experiment tracking](../concepts/cards/experiment-tracking.md)
- [model registry](../concepts/cards/model-registry.md)
- [data validation](../concepts/cards/data-validation.md)

## Exercise

Run the complete and incomplete records. Add a record with debt missing, then check the reported field. Explain why one bad request may call for a hold while a sudden rise in invalid records may justify rollback.

## Practice

- [Run the matching lab](../labs/0206-the-ml-lifecycle.md).

## Check yourself

1. The candidate starts returning null income values after a schema change. What signal can you inspect before final labels arrive?
2. The previous model is available but expects the old feature schema. What has to roll back with it?
3. Which evidence would justify trying again?

??? question "Answer guidance"
    1. Compare null rates and schema validation failures with the prior release.
    2. Restore the compatible feature pipeline or deploy a verified adapter along with the model.
    3. Replay representative requests end to end with the compatible versions and confirm the null spike is gone.
