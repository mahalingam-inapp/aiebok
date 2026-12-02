# Lab 5.3 — Context Construction

## Objective

Run the packer twice. Change the budget enough to remove one optional passage, then go below the minimum required size. Record the retained IDs or the failure result.

## Prerequisites

- Book 5: Prompt and Context Engineering, chapter 3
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

1. The required sections alone exceed the budget. What does the packer in the lesson return?
2. Why should the source text be counted using the deployed tokenizer before sizing production context?
3. What should stay fixed when comparing two packing strategies?

??? question "Answer guidance"
    1. It returns no valid packed result. A caller can shorten the request or hand off.
    2. Token counts vary by model and settings, and serialization adds overhead.
    3. Use the same budget, required fields, evidence set, and expected decisions.
