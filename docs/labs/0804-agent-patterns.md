# Lab 8.4 — Agent Patterns

## Objective

Compare one workflow with a supervisor and two readers for the same small task. List calls, expected handoffs, and how both approaches check the same final fact.

## Prerequisites

Book [Agent Systems](../books/08-agent-systems/index.md), chapter 4.

## Run

```bash
python labs/0804-agent-patterns/main.py
python -m pytest labs/0804-agent-patterns/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. A supervisor delegates retrieval to two workers. What should each worker return?
2. How would an independent reviewer check a critical claim?
3. Which simpler design should the supervisor pattern be compared with?

??? question "Answer guidance"
    1. A scoped result with source IDs and an explicit failure status.
    2. Consult the original authorized evidence and validate the claim against a stated rule.
    3. One workflow using parallel read-only tools and the same final verification.
