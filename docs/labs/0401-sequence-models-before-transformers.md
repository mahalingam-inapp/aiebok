# Lab 4.1 — Sequence Models Before Transformers

## Objective

List the candidates returned from the bigram example. Construct two prefixes with the same final token but different required next tokens and show why a bigram cannot distinguish them.

## Prerequisites

Book [Transformers and Foundation Models](../books/04-transformers-and-foundation-models/index.md), chapter 1.

## Run

```bash
python labs/0401-sequence-models-before-transformers/main.py
python -m pytest labs/0401-sequence-models-before-transformers/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. A bigram model conditions on one previous token. Can it distinguish two different histories ending in the same token?
2. Why might a recurrent model still struggle to use a fact from much earlier in a long ticket?
3. How would you compare the models on that limitation?

??? question "Answer guidance"
    1. It assigns both histories the same next-token distribution.
    2. Its hidden state must carry that information across many updates. Early details can be lost.
    3. Evaluate on the same held-out cases where the answer depends on an early fact and control for corpus and final context.
