# Lab 13.3 — Image and Video Generation

## Objective

Score one synthetic generated asset on brand, safety, and provenance. Change the rights status and show whether the same asset can still be released.

## Prerequisites

Book [Multimodal and Frontier Systems](../books/13-multimodal-and-frontier-systems/index.md), chapter 3.

## Run

```bash
python labs/1303-image-and-video-generation/main.py
python -m pytest labs/1303-image-and-video-generation/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. A generated graphic meets its brand target and fails source-rights review. Is it ready to publish?
2. What evidence belongs with an approved version?
3. How would you distinguish a failed conditioning request from a later edit?

??? question "Answer guidance"
    1. No. Treat source-rights review as a release requirement.
    2. Record asset source, model and settings where permitted, reviewer, and distribution permission.
    3. Compare the original generation inputs and output before reviewing the recorded edit history.
