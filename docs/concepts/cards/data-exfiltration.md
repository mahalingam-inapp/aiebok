# Data Exfiltration

## Core explanation

Data exfiltration via AI occurs when prompts or tools leak secrets, PII, or restricted docs to unauthorized parties.

## Example

Injection tricking model to dump system prompt or customer list into chat.

## Check your understanding

Red-team exfil scenarios; verify DLP blocks and zero successful leaks in test.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Prompt Injection](../../concepts/cards/prompt-injection.md)
- [Sandboxing](../../concepts/cards/sandboxing.md)
- [Threat Modeling](../../concepts/cards/threat-modeling.md)
- [Tool Abuse](../../concepts/cards/tool-abuse.md)

## Related chapters

- [04 Security Of Ai Systems](../../books/10-evaluation-safety-and-governance/04-security-of-ai-systems.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
