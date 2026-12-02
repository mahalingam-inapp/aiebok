# Data Residency

## Core explanation

Data residency restricts processing and storage to approved geographic regions for legal compliance.

## Example

EU customer prompts and indexes stay in eu-west inference and storage only.

## Check your understanding

Validate data plane region tags on every storage and inference resource.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Audit](../../concepts/cards/audit.md)
- [Authorization](../../concepts/cards/authorization.md)
- [Identity](../../concepts/cards/identity.md)
- [Multi Tenancy](../../concepts/cards/multi-tenancy.md)

## Related chapters

- [02 Identity Data And Trust Boundaries](../../books/12-cloud-and-enterprise-ai-architecture/02-identity-data-and-trust-boundaries.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
