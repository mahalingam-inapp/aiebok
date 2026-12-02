# Lab 10.5 — Responsible AI and Risk

## Objective

Compare grammar assistance and a promotion recommendation. Name the affected person, what an erroneous output would change, and a way for someone to correct the evidence.

## Prerequisites

Book [Evaluation, Safety, and Governance](../books/10-evaluation-safety-and-governance/index.md), chapter 5.

## Run

```bash
python labs/1005-responsible-ai-and-risk/main.py
python -m pytest labs/1005-responsible-ai-and-risk/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. Why do a grammar correction and a promotion recommendation need different review?
2. What should a reviewer have to contest a consequential recommendation?
3. What change warrants repeating the risk evaluation?

??? question "Answer guidance"
    1. The recommendation can affect a person's opportunities and needs stronger review.
    2. The source evidence, policy, ability to correct factual errors, and a clear escalation route.
    3. Reevaluate when the affected population, decision use, or inputs change materially.
