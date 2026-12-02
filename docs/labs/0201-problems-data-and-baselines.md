# Lab 2.1 — Problems, Data, and Baselines

## Objective

Draw a split for six synthetic tickets, two of which share an incident ID. Reserve the newest incident and show which features exist before a new ticket is routed.

## Prerequisites

Book [Machine Learning Systems](../books/02-machine-learning-systems/index.md), chapter 1.

## Run

```bash
python labs/0201-problems-data-and-baselines/main.py
python -m pytest labs/0201-problems-data-and-baselines/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. Four of six tickets are routine. What accuracy does always predicting routine achieve?
2. A feature records which team closed the ticket. Can you use it to predict the queue at intake?
3. How should you split data if copies of a ticket share one incident ID?

??? question "Answer guidance"
    1. Four out of six, or about 67%.
    2. No. The closing team is recorded after the prediction.
    3. Keep all copies of an incident together. Use later incidents to test performance on future traffic.
