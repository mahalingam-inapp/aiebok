# Lab 11.4 — Inference Infrastructure

## Objective

Use the simulated batch sizes in the demonstration. Calculate relative throughput, then add a queue delay estimate and explain how you would measure real tail latency.

## Prerequisites

- Book 11: Training, Serving, and AI Operations, chapter 4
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

1. Throughput rises at batch eight. Does it prove individual requests finish sooner?
2. Do unrelated requests prevent a KV cache helping autoregressive decoding within each request?
3. What should a real serving test record besides throughput?

??? question "Answer guidance"
    1. No. A request may wait for batching or have a longer completion time.
    2. No. Prior keys and values are still cached within each sequence. Cross-request sharing is separate.
    3. Measure queue delay, first-token latency, total latency, and peak memory under a defined workload.
