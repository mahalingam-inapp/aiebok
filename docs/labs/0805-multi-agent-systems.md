# Lab 8.5 — Multi-Agent Systems

## Objective

Replay the two conflicting policy caps. Add the version and source of each value, and return a review result when there is no controlling source.

## Prerequisites

Book [Agent Systems](../books/08-agent-systems/index.md), chapter 5.

## Run

```bash
python labs/0805-multi-agent-systems/main.py
python -m pytest labs/0805-multi-agent-systems/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. Two workers report 240 and 300 for one policy cap. Should the aggregator average them?
2. What information makes the disagreement resolvable?
3. What should the system do while the conflict is unresolved?

??? question "Answer guidance"
    1. No. The numbers are competing factual claims.
    2. Record the source version, extracted passage, and worker identity for each.
    3. Withhold the action and send the evidence to review.
