# Audit Evidence

## Core explanation

Audit evidence collects eval reports, approvals, change logs, and incident records demonstrating controlled AI delivery.

## Example

Release ticket links eval v47 pass, security review, and canary metrics.

## Check your understanding

Auditor can trace any prod model version to eval artifact and approver within 15 minutes.

## When to use

Use for any system combining untrusted user content, tools, or external retrieval.

## Limits

Do not treat a single prompt rule as sufficient without tests and monitoring.

## Common failure modes

- Prompt injection via retrieved or pasted content
- Tool abuse exfiltrating secrets
- Missing authorization on retrieval paths


## Related concepts

- [Ai Inventory](../../concepts/cards/ai-inventory.md)
- [Incident Response](../../concepts/cards/incident-response.md)
- [Model Cards](../../concepts/cards/model-cards.md)
- [Risk Tiers](../../concepts/cards/risk-tiers.md)

## Related chapters

- [06 Governance And Assurance](../../books/10-evaluation-safety-and-governance/06-governance-and-assurance.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
