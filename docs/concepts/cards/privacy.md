# Privacy

## Core explanation

Privacy limits collection, retention, and exposure of personal data in training, logs, and outputs. GDPR and similar laws define user rights.

## Example

Support logs must redact credit card numbers; retention capped at 90 days.

## Check your understanding

Run PII scanner on logs and outputs; zero high-severity findings before release.

## When to use

Use for any system combining untrusted user content, tools, or external retrieval.

## Limits

Do not treat a single prompt rule as sufficient without tests and monitoring.

## Common failure modes

- Prompt injection via retrieved or pasted content
- Tool abuse exfiltrating secrets
- Missing authorization on retrieval paths


## Related concepts

- [Fairness](../../concepts/cards/fairness.md)
- [Human Oversight](../../concepts/cards/human-oversight.md)
- [Impact Assessment](../../concepts/cards/impact-assessment.md)
- [Transparency](../../concepts/cards/transparency.md)

## Related chapters

- [05 Responsible Ai And Risk](../../books/10-evaluation-safety-and-governance/05-responsible-ai-and-risk.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
