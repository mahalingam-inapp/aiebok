# Lab 10.3 — Evaluation by System Stage

## Objective

Add a case with correct retrieval and an invalid response shape. Show the first failing stage, then compare that diagnosis with an overall pass count.

## Prerequisites

Book [Evaluation, Safety, and Governance](../books/10-evaluation-safety-and-governance/index.md), chapter 3.

## Run

```bash
python labs/1003-evaluation-by-system-stage/main.py
python -m pytest labs/1003-evaluation-by-system-stage/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. A correct source is absent from the top results. Which stage failed first?
2. The source is present but the final answer misstates its number. Where do you investigate next?
3. Why keep a full journey check alongside both stage checks?

??? question "Answer guidance"
    1. Retrieval, assuming the source was available and authorized.
    2. Check grounding and citation verification against the exact returned passage.
    3. Interactions can fail even when isolated components pass.
