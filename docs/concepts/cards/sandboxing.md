# Sandboxing

## Core explanation

Sandboxing isolates code execution, browsing, or file access in restricted environments with network and filesystem limits.

## Example

Python tool runs in container without egress except allowlisted APIs.

## Check your understanding

Attempt filesystem and network escapes in sandbox test suite monthly.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Data Exfiltration](../../concepts/cards/data-exfiltration.md)
- [Prompt Injection](../../concepts/cards/prompt-injection.md)
- [Threat Modeling](../../concepts/cards/threat-modeling.md)
- [Tool Abuse](../../concepts/cards/tool-abuse.md)

## Related chapters

- [04 Security Of Ai Systems](../../books/10-evaluation-safety-and-governance/04-security-of-ai-systems.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
