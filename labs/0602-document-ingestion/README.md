# Lab 6.2 — Document Ingestion

## Objective

Draw two versions of the same policy table. Give each indexed chunk a version, source, location, and effective access rule. Mark which records an unauthorized user may retrieve.

## Prerequisites

- Book 6: Knowledge and Retrieval Systems, chapter 2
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

1. Two policy revisions give different allowances. What does each indexed passage need to identify?
2. A user can read the document title but cannot read its text. May that text enter the answer prompt?
3. What test detects swapped table columns early?

??? question "Answer guidance"
    1. The source document, version, and location within it.
    2. No. Apply the effective passage or document scope before returning evidence.
    3. Use a table with distinct known values and assert the extracted value stays associated with the correct row and column.
