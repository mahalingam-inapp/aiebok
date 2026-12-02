# Release Gates

## Core explanation

Release gates block deployment until eval, security, and performance criteria pass. They encode organizational risk tolerance numerically.

## Example

No deploy if faithfulness drops >2 points or p95 latency exceeds SLO.

## Check your understanding

Automate gate checks in CI/CD with auditable pass/fail artifacts.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Adversarial Tests](../../concepts/cards/adversarial-tests.md)
- [Contract Tests](../../concepts/cards/contract-tests.md)
- [Eval Datasets](../../concepts/cards/eval-datasets.md)
- [Unit Tests](../../concepts/cards/unit-tests.md)

## Related chapters

- [04 Testing Ai Systems](../../books/09-ai-software-and-product-engineering/04-testing-ai-systems.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
