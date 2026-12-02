# Lab 13.2 — Speech and Audio

## Objective

Transcribe or use a supplied short reference and mark a low-confidence span. Report word errors separately from speaker attribution errors.

## Prerequisites

- Book 13: Multimodal and Frontier Systems, chapter 2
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

1. Which span in the example goes to review, one at 0.95 or one at 0.55?
2. What should be shown if a speaker's identity is unclear?
3. What should a streaming evaluation record beyond word errors?

??? question "Answer guidance"
    1. The lower-confidence span at 0.55.
    2. Show the timestamped words and mark the speaker unknown.
    3. Record time to partial and final transcripts and track attribution errors separately.
