# Lab 6.5 — RAG Generation and Citations

## Objective

Change the answer in the citation fixture while keeping its source ID. Test a wrong number and a wrong unit, and show the abstention when the source is absent.

## Prerequisites

Book [Knowledge and Retrieval Systems](../books/06-knowledge-and-retrieval-systems/index.md), chapter 5.

## Run

```bash
python labs/0605-rag-generation-and-citations/main.py
python -m pytest labs/0605-rag-generation-and-citations/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. A source states 30 days. The answer says 30 hours. Should the citation pass?
2. Does a valid source ID prove the cited passage supports the answer?
3. What is the appropriate behavior when there is no usable source?

??? question "Answer guidance"
    1. No. The unit changes the meaning.
    2. No. Check the precise passage and its revision against the claim.
    3. Abstain or ask for the missing information without inventing a source.
