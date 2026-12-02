# Lab 11.1 — Choosing Adaptation

## Objective

Classify a stale policy fact, inconsistent JSON format, and a current inventory count. Pick the smallest intervention and define how to test each result.

## Prerequisites

Book [Training, Serving, and AI Operations](../books/11-training-serving-and-ai-operations/index.md), chapter 1.

## Run

```bash
python labs/1101-choosing-adaptation/main.py
python -m pytest labs/1101-choosing-adaptation/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. A policy changes weekly and responses must cite it. Which intervention should you try first?
2. When is a prompt-only baseline appropriate?
3. What evidence would justify trying supervised fine-tuning?

??? question "Answer guidance"
    1. Use authorized retrieval against the current policy and verify citations.
    2. When the facts are already available and the issue is response format, style, or task interpretation.
    3. A repeatable held-out behavior gap after prompting, plus adequate examples and a regression suite.
