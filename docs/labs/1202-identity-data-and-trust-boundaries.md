# Lab 12.2 — Identity, Data, and Trust Boundaries

## Objective

Draw Alice's permitted and denied query paths across two teams. Show where authentic identity is checked and where the source decision is enforced.

## Prerequisites

Book [Cloud and Enterprise AI Architecture](../books/12-cloud-and-enterprise-ai-architecture/index.md), chapter 2.

## Run

```bash
python labs/1202-identity-data-and-trust-boundaries/main.py
python -m pytest labs/1202-identity-data-and-trust-boundaries/test_lab.py -q
```

## Turn the exercise into a test

Save the supplied result as a regression case. For the changed input, write down the exact output or decision your experiment should produce. The bundled test checks that the original program runs. Add an assertion for the new behavior before calling the variation complete.

For tool setup and a full example, see the [spec-driven workflow guide](../getting-started/spec-driven-workflow.md).


## Check your understanding

1. Alice signs in successfully. Does that entitle her to view another team's policy?
2. Where should tenancy filters get their team identifier?
3. What should a cross-team test confirm?

??? question "Answer guidance"
    1. No. Authentication establishes identity. Authorization checks access.
    2. Derive it from server-verified identity and policy, not from free-form user input.
    3. An authorized request returns its team's document and cannot see the other team's evidence.
