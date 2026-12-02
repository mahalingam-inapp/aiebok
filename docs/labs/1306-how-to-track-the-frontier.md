# Lab 13.6 — How to Track the Frontier

## Objective

Choose a measurable claim, define a matched baseline, and record what would falsify it. Run a local comparison or mark your plan as awaiting measurement.

## Prerequisites

Book [Multimodal and Frontier Systems](../books/13-multimodal-and-frontier-systems/index.md), chapter 6.

## Run

```bash
python labs/1306-how-to-track-the-frontier/main.py
python -m pytest labs/1306-how-to-track-the-frontier/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. A vendor claims a framework is twice as fast. What test condition is missing?
2. What would a component ablation reveal?
3. What should your reproduction report if the result does not repeat?

??? question "Answer guidance"
    1. Define the baseline, hardware, workload, concurrency, and what interval was timed.
    2. It estimates the contribution of one changed component under fixed conditions.
    3. Show your configuration, measured difference, and remaining setup differences that could explain it.
