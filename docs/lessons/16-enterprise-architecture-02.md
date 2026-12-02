# Identity, Data, and Trust Boundaries

**Lesson ID:** `16-enterprise-architecture-02`

## Objective

Apply authentication, authorization, tenancy, secrets, encryption, residency, lineage, and audit to AI data flows.

## Read

- Primary: [Identity, Data, and Trust Boundaries](../books/12-cloud-and-enterprise-ai-architecture/02-identity-data-and-trust-boundaries.md)

## Core concepts

- [identity](../concepts/cards/identity.md)
- [authorization](../concepts/cards/authorization.md)
- [multi-tenancy](../concepts/cards/multi-tenancy.md)

## Exercise

Draw Alice's permitted and denied query paths across two teams. Show where authentic identity is checked and where the source decision is enforced.

## Practice

- [Run the matching lab](../labs/1202-identity-data-and-trust-boundaries.md).

## Check yourself

1. Alice signs in successfully. Does that entitle her to view another team's policy?
2. Where should tenancy filters get their team identifier?
3. What should a cross-team test confirm?

??? question "Answer guidance"
    1. No. Authentication establishes identity. Authorization checks access.
    2. Derive it from server-verified identity and policy, not from free-form user input.
    3. An authorized request returns its team's document and cannot see the other team's evidence.
