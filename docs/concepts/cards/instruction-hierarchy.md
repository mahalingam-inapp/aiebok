# Instruction Hierarchy

## Core explanation

Instruction hierarchy ranks system, developer, and user messages so lower-priority text cannot override safety or policy. It is essential when untrusted content appears in context.

## Example

Retrieved web pages must not outrank the system prompt forbidding credential disclosure.

## Check your understanding

Inject conflicting instructions at each level and verify system policy wins.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Constraints](../../concepts/cards/constraints.md)
- [Delimiters](../../concepts/cards/delimiters.md)
- [Few Shot Examples](../../concepts/cards/few-shot-examples.md)
- [Roles](../../concepts/cards/roles.md)

## Related chapters

- [01 Instructions That Work](../../books/05-prompt-and-context-engineering/01-instructions-that-work.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
