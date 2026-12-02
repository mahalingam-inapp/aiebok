# Lab 3.1 — Why Language Is Hard

## Objective

Write two interpretations for “Can I roll PTO?” and one clarification request. Add an exact policy-ID query and a paraphrase with the same expected source.

## Prerequisites

Book [Language and Representation](../books/03-language-and-representation/index.md), chapter 1.

## Run

```bash
python labs/0301-why-language-is-hard/main.py
python -m pytest labs/0301-why-language-is-hard/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. A search box receives “Can I roll PTO?” What information is the user likely seeking?
2. A new employee does not know what “PTO” means. Is the missing information a grammatical problem?
3. What two queries would you keep in a test set for the same policy?

??? question "Answer guidance"
    1. Whether unused paid time off can carry over.
    2. No. The terms lack shared organizational context.
    3. Use both “PTO rollover” and “What happens to unused vacation days next year?” with the same expected source.
