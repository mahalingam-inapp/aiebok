# Lab 12.4 — Azure Managed AI

## Objective

Map a group claim to an Azure search filter and test a user removed from that group. Document what remains under the application owner's control.

## Prerequisites

Book [Cloud and Enterprise AI Architecture](../books/12-cloud-and-enterprise-ai-architecture/index.md), chapter 4.

## Run

```bash
python labs/1204-azure-managed-ai/main.py
python -m pytest labs/1204-azure-managed-ai/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. An Entra group claim is useful for filtering documents. What check must precede using it?
2. Why avoid placing provider-specific claim names throughout business logic?
3. Which user change should an acceptance test include?

??? question "Answer guidance"
    1. Validate the token and map the trusted claim to the application's authorization rules.
    2. A single adapter can translate claims and reduce the work of migrating identity providers.
    3. Remove a user from an allowed group and verify when access is revoked.
