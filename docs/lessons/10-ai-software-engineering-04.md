# Testing AI Systems

**Lesson ID:** `10-ai-software-engineering-04`

## Objective

Combine unit, contract, integration, scenario, regression, adversarial, and human tests across deterministic and probabilistic components.

## Read

- Primary: [Testing AI Systems](../books/09-ai-software-and-product-engineering/04-testing-ai-systems.md)

## Core concepts

- [unit tests](../concepts/cards/unit-tests.md)
- [contract tests](../concepts/cards/contract-tests.md)
- [eval datasets](../concepts/cards/eval-datasets.md)

## Exercise

Write an exact test for the output schema and a separate scenario test for a missing fact. Show which check catches a plausible unsupported answer.

## Practice

- [Run the matching lab](../labs/0904-testing-ai-systems.md).

## Check yourself

1. What test catches a parser accepting a required field of the wrong type?
2. Which test reveals a fluent answer when the expected outcome is abstention?
3. How should a release handle one failed critical case despite a high aggregate score?

??? question "Answer guidance"
    1. Use an exact schema or contract assertion.
    2. Replay an end-to-end case with missing evidence and score the response against the abstention rule.
    3. Hold if critical cases must all pass, and record the failing case and the revision.
