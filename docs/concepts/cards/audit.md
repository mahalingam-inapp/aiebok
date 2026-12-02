# Audit

## Core explanation

Audit logs record who accessed which models, documents, and tools with immutable retention for compliance.

## Example

Log entry: user, query hash, retrieved doc IDs, model version, timestamp.

## Check your understanding

Simulate auditor request; produce complete trail for sample user within SLA.

## When to use

Use for any system combining untrusted user content, tools, or external retrieval.

## Limits

Do not treat a single prompt rule as sufficient without tests and monitoring.

## Common failure modes

- Prompt injection via retrieved or pasted content
- Tool abuse exfiltrating secrets
- Missing authorization on retrieval paths


## Related concepts

- [Authorization](../../concepts/cards/authorization.md)
- [Data Residency](../../concepts/cards/data-residency.md)
- [Identity](../../concepts/cards/identity.md)
- [Multi Tenancy](../../concepts/cards/multi-tenancy.md)

## Related chapters

- [02 Identity Data And Trust Boundaries](../../books/12-cloud-and-enterprise-ai-architecture/02-identity-data-and-trust-boundaries.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
