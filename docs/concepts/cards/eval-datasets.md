# Eval Datasets

## Core explanation

Eval datasets are labeled or rubric-scored cases representing production risks and happy paths. They must refresh as products and policies evolve.

## Example

200 support queries with gold answers updated quarterly after product launches.

## Check your understanding

Version eval dataset with changelog and rerun full suite monthly.

## When to use

Use when behavior must change systematically across many examples and prompts alone cannot reach quality or format targets.

## Limits

Skip when RAG, better prompts, or routing fix the gap with less regression risk.

## Common failure modes

- Overfitting small curated sets
- Catastrophic forgetting of general capabilities
- Train-serve skew from preprocessing differences


## Related concepts

- [Adversarial Tests](../../concepts/cards/adversarial-tests.md)
- [Contract Tests](../../concepts/cards/contract-tests.md)
- [Release Gates](../../concepts/cards/release-gates.md)
- [Unit Tests](../../concepts/cards/unit-tests.md)

## Related chapters

- [04 Testing Ai Systems](../../books/09-ai-software-and-product-engineering/04-testing-ai-systems.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
