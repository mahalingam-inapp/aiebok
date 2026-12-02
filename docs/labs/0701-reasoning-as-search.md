# Lab 7.1 — Reasoning as Search

## Objective

Run the bounded-search example at the supplied budget and a smaller one. Record what was expanded, what remains, and how you would distinguish partial progress from success.

## Prerequisites

Book [Reasoning and Tool Use](../books/07-reasoning-and-tool-use/index.md), chapter 1.

## Run

```bash
python labs/0701-reasoning-as-search/main.py
python -m pytest labs/0701-reasoning-as-search/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. A researcher can follow only three evidence links. What should count toward the budget?
2. What should the workflow do when none of those links resolves the question?
3. What two cases would reveal whether branching helps?

??? question "Answer guidance"
    1. Count each attempted expansion or tool call according to the stated contract.
    2. Return the best verified partial evidence or an explicit unresolved result.
    3. Compare an easy case answered by the first source and a case with conflicting or incomplete first evidence.
