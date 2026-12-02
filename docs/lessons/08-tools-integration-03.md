# Reasoning-System Economics

**Lesson ID:** `08-tools-integration-03`

## Objective

Balance accuracy, latency, token use, parallel candidates, tool calls, caches, failure rates, and task value.

## Read

- Primary: [Reasoning-System Economics](../books/07-reasoning-and-tool-use/06-reasoning-system-economics.md)

## Core concepts

- [test-time compute](../concepts/cards/test-time-compute.md)
- [latency](../concepts/cards/latency.md)
- [cost-quality curves](../concepts/cards/cost-quality-curves.md)

## Exercise

Compare the fixture's cost and quality for the two routes. Choose a maximum budget and write down when unresolved cases should pass to review.

## Practice

- [Run the matching lab](../labs/0706-reasoning-system-economics.md).

## Check yourself

1. The fixture reports quality 0.78 at cost 1 and 0.86 at cost 3. What does the higher-cost policy buy in this comparison?
2. Which cohort would you inspect before escalating every case?
3. What should happen when the verifier times out?

??? question "Answer guidance"
    1. An increase of 0.08 in fixture quality for two additional cost units.
    2. Separate difficult cases that may gain from easy cases that already pass under the cheaper policy.
    3. Stop at the deadline and use the approved fallback or return unresolved.
