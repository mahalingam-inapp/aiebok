# Lab 3.2 — Corpora and Text Pipelines

## Objective

Run the normalization example with composed and decomposed café. Add a format character case. Store the original alongside the normalized form and record which changes are deliberate.

## Prerequisites

Book [Language and Representation](../books/03-language-and-representation/index.md), chapter 2.

## Run

```bash
python labs/0302-corpora-and-text-pipelines/main.py
python -m pytest labs/0302-corpora-and-text-pipelines/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. One copy of café uses a combining accent. What does NFC do to the two spellings in the example?
2. Why does the zero-width character in the PTO example survive?
3. What would you store so another reader can reproduce what happened?

??? question "Answer guidance"
    1. It converts both canonically equivalent strings to the same form.
    2. NFC composes equivalent Unicode sequences. Removing format characters requires a separate, deliberate policy.
    3. Preserve the original text and record the normalization rule or version used for indexing.
