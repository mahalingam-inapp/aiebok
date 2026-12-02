# Security Basics for Assistants

**Lesson ID:** `sup-security-basics`

## Objective

Threat-model untrusted content and tools.

## Read

- Primary: [Security Basics for Assistants](../books/10-evaluation-safety-and-governance/04-security-of-ai-systems.md)

## Core concepts

- [prompt injection](../concepts/cards/prompt-injection.md)
- [adversarial tests](../concepts/cards/adversarial-tests.md)
- [authorization](../concepts/cards/authorization.md)

## Exercise

Replay synthetic cases in a local fixture and document how the application enforces permissions.

## Check yourself

Replay benign synthetic content that requests an action the caller cannot take. Show that the action is denied and the destination is unchanged. Also record a permitted case.
