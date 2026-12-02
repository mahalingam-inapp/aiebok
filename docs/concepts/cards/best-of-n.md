# Best Of N

## Core explanation

Best-of-N generates N candidates and selects the best by a scorer or verifier. Quality rises with N but so do cost and latency.

## Example

Generate ten JSON plans; pick the one passing all schema and dependency checks.

## Check your understanding

Plot task success versus N and identify diminishing returns knee.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Critique](../../concepts/cards/critique.md)
- [Self Consistency](../../concepts/cards/self-consistency.md)
- [Tests](../../concepts/cards/tests.md)
- [Verifiers](../../concepts/cards/verifiers.md)

## Related chapters

- [03 Verification And Critique](../../books/07-reasoning-and-tool-use/03-verification-and-critique.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
