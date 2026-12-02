# Threat Modeling

## Core explanation

Threat modeling systematically identifies assets, adversaries, and attack paths for AI systems—STRIDE, attack trees adapted for LLM risks.

## Example

Diagram data flow from user → retrieval → model → tools noting untrusted inputs.

## Check your understanding

Produce threat model doc with mitigations mapped to each high-severity threat.

## When to use

Use for any system combining untrusted user content, tools, or external retrieval.

## Limits

Do not treat a single prompt rule as sufficient without tests and monitoring.

## Common failure modes

- Prompt injection via retrieved or pasted content
- Tool abuse exfiltrating secrets
- Missing authorization on retrieval paths


## Related concepts

- [Data Exfiltration](../../concepts/cards/data-exfiltration.md)
- [Prompt Injection](../../concepts/cards/prompt-injection.md)
- [Sandboxing](../../concepts/cards/sandboxing.md)
- [Tool Abuse](../../concepts/cards/tool-abuse.md)

## Related chapters

- [04 Security Of Ai Systems](../../books/10-evaluation-safety-and-governance/04-security-of-ai-systems.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
