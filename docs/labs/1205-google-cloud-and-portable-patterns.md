# Lab 12.5 — Google Cloud and Portable Patterns

## Objective

Use the workbook's provider mappings to draw the same request through two clouds. Separate portable source data from provider-specific indexing and permissions.

## Prerequisites

Book [Cloud and Enterprise AI Architecture](../books/12-cloud-and-enterprise-ai-architecture/index.md), chapter 5.

## Run

```bash
python labs/1205-google-cloud-and-portable-patterns/main.py
python -m pytest labs/1205-google-cloud-and-portable-patterns/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. A team exports embedding vectors in Parquet. Does that guarantee compatibility with a replacement encoder?
2. What else should be retained for reindexing?
3. Which behavior should the replacement adapter demonstrate?

??? question "Answer guidance"
    1. No. The representation depends on the encoder and preprocessing.
    2. Preserve authorized source records, stable IDs, filter metadata, and the indexing manifest.
    3. Run the same queries under the same permissions and compare ranking and denial behavior.
