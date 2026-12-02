# Lab 8.6 — Operating Long-Running Agents

## Objective

Draw the lease timeline for two simulated workers. Identify when takeover is allowed and demonstrate how the destination prevents a duplicate write.

## Prerequisites

- Book 8: Agent Systems, chapter 6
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

1. A worker's lease expires while a request is still in flight. May a new worker take over?
2. Why can takeover still produce two writes?
3. How do you test recovery?

??? question "Answer guidance"
    1. Yes, once the queue grants a new lease.
    2. The original worker may still finish. The destination needs idempotency or must reject stale workers.
    3. Interrupt a worker just after a simulated effect, then resume and confirm a single stored result.
