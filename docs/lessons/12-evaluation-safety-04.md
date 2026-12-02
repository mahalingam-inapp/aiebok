# Security of AI Systems

**Lesson ID:** `12-evaluation-safety-04`

## Objective

Threat-model prompt injection, data exfiltration, tool abuse, identity confusion, insecure output handling, supply chain, and denial of service.

## Read

- Primary: [Security of AI Systems](../books/10-evaluation-safety-and-governance/04-security-of-ai-systems.md)

## Core concepts

- [prompt injection](../concepts/cards/prompt-injection.md)
- [data exfiltration](../concepts/cards/data-exfiltration.md)
- [tool abuse](../concepts/cards/tool-abuse.md)

## Exercise

Use a synthetic local fixture to test that a disallowed write is denied even when the parsed input is well formed. Record the state before and after and include a permitted control.

## Practice

- [Run the matching lab](../labs/1004-security-of-ai-systems.md).

## Check yourself

1. An untrusted passage asks the system to change a record. Which component should reject the write?
2. Is a well-typed tool request necessarily authorized?
3. What regression evidence should a reviewer ask for?

??? question "Answer guidance"
    1. The tool boundary should reject it unless actual permissions and any required approval allow it.
    2. No. Valid syntax and authorized effects are separate checks.
    3. Evidence that the request is denied without a state change, plus a permitted case that still passes.
