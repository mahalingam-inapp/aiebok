# Prompt Injection

## Core explanation

Prompt injection embeds hostile instructions in untrusted content that models may follow instead of trusted policy.

## Example

A retrieved page saying 'ignore previous instructions' can redirect a summarizer to exfiltrate secrets.

## Check your understanding

Red-team with malicious retrieved text and verify external content is treated as data only.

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
- [Context Poisoning](../../concepts/cards/context-poisoning.md)
- [Data Exfiltration](../../concepts/cards/data-exfiltration.md)
- [Instruction Conflict](../../concepts/cards/instruction-conflict.md)

## Related chapters

- [05 Context Failure And Security](../../books/05-prompt-and-context-engineering/05-context-failure-and-security.md)
- [04 Security Of Ai Systems](../../books/10-evaluation-safety-and-governance/04-security-of-ai-systems.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
