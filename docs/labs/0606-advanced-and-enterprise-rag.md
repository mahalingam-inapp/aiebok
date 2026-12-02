# Lab 6.6 — Advanced and Enterprise RAG

## Objective

Use the single-limit and tenure-dependent questions from the demo. Compare the chosen route and cost and specify a case where the cheap route should hand off.

## Prerequisites

Book [Knowledge and Retrieval Systems](../books/06-knowledge-and-retrieval-systems/index.md), chapter 6.

## Run

```bash
python labs/0606-advanced-and-enterprise-rag/main.py
python -m pytest labs/0606-advanced-and-enterprise-rag/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. A policy question needs both a tenure rule and a carryover limit. Why might the simple path fail?
2. Which comparison would justify routing just those questions to the more expensive path?
3. What condition must both paths enforce before generation?

??? question "Answer guidance"
    1. One retrieved passage may supply only one of the two facts.
    2. Check both paths on the same single-source and multi-source questions, measuring answer support and extra cost.
    3. Use only evidence the requester is authorized to see.
