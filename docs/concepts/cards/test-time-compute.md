# Test Time Compute

## Core explanation

Test-time compute spends extra inference—search, sampling, verification—at query time to improve accuracy. It trades latency and cost for quality on hard inputs.

## Example

Spending 5× tokens on best-of-N may be worth it for $10k loan decisions only.

## Check your understanding

Plot quality versus total tokens and mark Pareto-optimal operating points.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Budgets](../../concepts/cards/budgets.md)
- [Cost Quality Curves](../../concepts/cards/cost-quality-curves.md)
- [Latency](../../concepts/cards/latency.md)
- [Routing](../../concepts/cards/routing.md)

## Related chapters

- [06 Reasoning System Economics](../../books/07-reasoning-and-tool-use/06-reasoning-system-economics.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
