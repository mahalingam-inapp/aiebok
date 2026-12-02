# Dataset Engineering

**Lesson ID:** `13-model-training-03`

## Objective

Curate, label, deduplicate, filter, balance, version, document, and protect training and evaluation data.

## Read

- Primary: [Dataset Engineering](../books/11-training-serving-and-ai-operations/03-dataset-engineering.md)

## Core concepts

- [data curation](../concepts/cards/data-curation.md)
- [synthetic data](../concepts/cards/synthetic-data.md)
- [deduplication](../concepts/cards/deduplication.md)

## Exercise

Find the overlapping case ID in the sample data. Add a copy with a new ID and devise a split that keeps the two records together.

## Practice

- [Run the matching lab](../labs/1103-dataset-engineering.md).

## Check yourself

1. Case 103 appears in training and evaluation. What must change before an honest evaluation?
2. Can unique IDs alone rule out leakage?
3. Why group records before splitting?

??? question "Answer guidance"
    1. Remove contamination and rerun on a split that the training process has not seen.
    2. No. Copies can have different IDs.
    3. It keeps near duplicates and records from the same underlying case on one side of the split.
