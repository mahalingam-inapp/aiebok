# Instruction Conflict

## Core explanation

Instruction conflict occurs when system, developer, user, or retrieved text give incompatible directives. Resolution policy must be explicit and tested.

## Example

User asks to bypass safety; system forbids it—the system policy must win consistently.

## Check your understanding

Catalog ten conflict scenarios and measure compliance with documented precedence rules.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Authorization](../../concepts/cards/authorization.md)
- [Context Poisoning](../../concepts/cards/context-poisoning.md)
- [Prompt Injection](../../concepts/cards/prompt-injection.md)
- [Provenance](../../concepts/cards/provenance.md)

## Related chapters

- [05 Context Failure And Security](../../books/05-prompt-and-context-engineering/05-context-failure-and-security.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
