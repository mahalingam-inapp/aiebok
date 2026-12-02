# Risk Tiers

## Core explanation

Risk tiers classify AI systems by potential harm—low, medium, high—driving eval depth, approval path, and monitoring.

## Example

Internal summarization is tier 1; automated credit decision is tier 3 with full gate package.

## Check your understanding

Assign tier per system; verify tier-3 systems have required controls before deploy.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Ai Inventory](../../concepts/cards/ai-inventory.md)
- [Audit Evidence](../../concepts/cards/audit-evidence.md)
- [Incident Response](../../concepts/cards/incident-response.md)
- [Model Cards](../../concepts/cards/model-cards.md)

## Related chapters

- [06 Governance And Assurance](../../books/10-evaluation-safety-and-governance/06-governance-and-assurance.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
