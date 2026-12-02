# Lab 12.3 — AWS Managed AI

## Objective

Use the example AWS mapping for a synthetic policy assistant. Add a test for which runtime identity can read which record. Keep deployment optional.

## Prerequisites

- Book 12: Cloud and Enterprise AI Architecture, chapter 3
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

1. In the example mapping, which AWS service supplies model access and which supplies search?
2. Does creating an OpenSearch index automatically enforce document permissions?
3. What deployment evidence would verify the mapped design?

??? question "Answer guidance"
    1. Bedrock supplies model access and OpenSearch supplies search.
    2. No. Configure and test the application and search authorization path.
    3. Replay allowed and denied requests with the actual runtime identity and verify the configured region.
