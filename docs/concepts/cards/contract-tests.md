# Contract Tests

## Core explanation

Contract tests verify integrations between services—API schemas, tool responses—without full end-to-end runs. They catch breaking changes early.

## Example

Consumer test asserts search API returns fields reranker expects.

## Check your understanding

Run contract tests in CI on every API schema change.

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
- [Eval Datasets](../../concepts/cards/eval-datasets.md)
- [Release Gates](../../concepts/cards/release-gates.md)
- [Unit Tests](../../concepts/cards/unit-tests.md)

## Related chapters

- [04 Testing Ai Systems](../../books/09-ai-software-and-product-engineering/04-testing-ai-systems.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
