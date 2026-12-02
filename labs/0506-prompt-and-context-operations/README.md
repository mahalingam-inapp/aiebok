# Lab 5.6 — Prompt and Context Operations

## Objective

Record the versions and quality change in the rollback example. Change the candidate score, predict which decision changes, and identify the version you would restore.

## Prerequisites

- Book 5: Prompt and Context Engineering, chapter 6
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

1. Candidate v1.4 falls three points in the demonstration. What does the gate decide?
2. Which request details would help isolate a context regression?
3. What should rollback restore so the result can be compared with the old behavior?

??? question "Answer guidance"
    1. The example chooses rollback.
    2. Compare the versions and IDs of the assembled sections, with any permitted diagnostics.
    3. Restore the tested prompt, assembly rules, and any paired model or index versions.
