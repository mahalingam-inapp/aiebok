# Lab 13.5 — Long Context, World Models, and Continual Learning

## Objective

Compare the workbook's fixture options on the same request. Add a restart requirement and identify which option exposes saved state for inspection.

## Prerequisites

Book [Multimodal and Frontier Systems](../books/13-multimodal-and-frontier-systems/index.md), chapter 5.

## Run

```bash
python labs/1305-long-context-world-models-and-continual-lea/main.py
python -m pytest labs/1305-long-context-world-models-and-continual-lea/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. The fixture assigns retrieval quality 0.91 and long context 0.88. Does this establish which wins in production?
2. Which workload might need explicit persistent state?
3. What must a fresh-policy comparison hold fixed?

??? question "Answer guidance"
    1. No. The numbers illustrate trade-offs and need measurement on the intended workload.
    2. Use persistent state for a workflow that must resume or inspect prior decisions across sessions.
    3. Use the same authorized source revisions and requests, and compare accuracy, latency, and cost.
