# Lab 6.1 — Knowledge Outside the Model

## Objective

Match three requests to data sources: today's count, the exact page of a handbook, and a friendlier draft. Explain what would make each answer checkable.

## Prerequisites

Book [Knowledge and Retrieval Systems](../books/06-knowledge-and-retrieval-systems/index.md), chapter 1.

## Run

```bash
python labs/0601-knowledge-outside-the-model/main.py
python -m pytest labs/0601-knowledge-outside-the-model/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. A user asks for today's headcount. What kind of source supports that answer?
2. For a citation to the exact policy page, what must retrieval preserve?
3. Which option would you try for tone when policy facts are already correct?

??? question "Answer guidance"
    1. Use an authorized query to the current system of record.
    2. Preserve the document revision and page or passage locator.
    3. Start with a prompt and examples, then measure whether the behavior warrants training.
