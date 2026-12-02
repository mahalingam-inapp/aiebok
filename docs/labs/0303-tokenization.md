# Lab 3.3 — Tokenization

## Objective

Follow the toy pair counts. Change one repeated pair and predict which pair wins. Keep a tie-breaking rule you can apply by hand.

## Prerequisites

Book [Language and Representation](../books/03-language-and-representation/index.md), chapter 3.

## Run

```bash
python labs/0303-tokenization/main.py
python -m pytest labs/0303-tokenization/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. The toy tokenizer counts four occurrences of 00. What becomes a merge candidate?
2. Does the tokenizer's toy output tell you the token count for a hosted model?
3. What would you measure when comparing two tokenizers on English and Finnish examples?

??? question "Answer guidance"
    1. The adjacent symbols 0 and 0.
    2. No. Counts depend on the deployed model's vocabulary and rules.
    3. Run both real tokenizers on the same examples and compare token counts and preservation of relevant words or identifiers.
