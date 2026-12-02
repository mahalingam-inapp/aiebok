# Lab 12.1 — Enterprise AI Building Blocks

## Objective

Map one policy question to the gateway, identity, retrieval, model, and logging components. Mark which component owns each decision before assigning cloud services.

## Prerequisites

- Book 12: Cloud and Enterprise AI Architecture, chapter 1
- Python 3.10+

## Time estimate

45–60 minutes

## Run

```bash
python main.py
python -m pytest test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../../docs/getting-started/spec-driven-workflow.md).


## Check your understanding

1. A policy assistant needs identity, search, and generation. Which should you map before choosing products?
2. What keeps a model-adapter replacement from forcing every caller to change?
3. What should a provider-swap test exercise?

??? question "Answer guidance"
    1. Map how the logical components handle each request, data, and failure.
    2. Use a stable interface for requests, responses, and errors.
    3. Run the same allowed and denied requests through both adapters and compare semantics, latency, and failures.
