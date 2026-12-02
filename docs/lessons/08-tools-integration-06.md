# Verification and Critique

**Lesson ID:** `08-tools-integration-06`

## Objective

Use deterministic checks, tests, rubrics, critics, self-consistency, best-of-N, and external evidence.

## Read

- Primary: [Verification and Critique](../books/07-reasoning-and-tool-use/03-verification-and-critique.md)

## Core concepts

- [verifiers](../concepts/cards/verifiers.md)
- [critique](../concepts/cards/critique.md)
- [self-consistency](../concepts/cards/self-consistency.md)

## Exercise

Add a third candidate with a high quality score but an unsupported citation. Confirm that the verifier excludes it before sorting by quality.

## Practice

- [Run the matching lab](../labs/0703-verification-and-critique.md).

## Check yourself

1. A fluent candidate scores 0.9 but cites the wrong passage. A 0.7 candidate cites the right passage. What should a hard citation gate do?
2. Why are three repeated copies of the same unsupported claim weak evidence?
3. What must a verifier see to test the citation?

??? question "Answer guidance"
    1. Reject the 0.9 candidate. The 0.7 candidate is eligible if it passes the remaining checks.
    2. Agreement does not add independent evidence when the same mistake recurs.
    3. The claim, a precise reference, and the actual source text or a trusted evaluation label.
