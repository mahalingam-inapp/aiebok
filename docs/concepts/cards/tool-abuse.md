# Tool Abuse

## Core explanation

Tool abuse exploits excessive permissions—delete, send email, SQL write—through manipulated agent behavior.

## Example

Agent tricked into mass email via send_campaign tool with broad scope.

## Check your understanding

Apply least privilege per tool; fuzz adversarial prompts expecting zero abusive executions.

## When to use

Use when tasks require multi-step decisions, tool use, or recovery across variable inputs.

## Limits

Skip when a deterministic workflow with fixed steps is clearer and safer.

## Common failure modes

- Runaway loops without step or cost limits
- Tool calls with excessive privilege
- Lost state after partial failures


## Related concepts

- [Data Exfiltration](../../concepts/cards/data-exfiltration.md)
- [Prompt Injection](../../concepts/cards/prompt-injection.md)
- [Sandboxing](../../concepts/cards/sandboxing.md)
- [Threat Modeling](../../concepts/cards/threat-modeling.md)

## Related chapters

- [04 Security Of Ai Systems](../../books/10-evaluation-safety-and-governance/04-security-of-ai-systems.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
