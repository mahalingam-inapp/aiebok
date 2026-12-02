# Delimiters

## Core explanation

Delimiters—XML tags, markdown fences, triple quotes—separate instructions from data so models parse structure reliably. Consistent delimiters reduce instruction–content bleed.

## Example

Wrapping user HTML in <document> tags prevents tags from being interpreted as instructions.

## Check your understanding

Test ten adversarial documents with and without delimiters and count instruction-following errors.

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
- [Few Shot Examples](../../concepts/cards/few-shot-examples.md)
- [Instruction Hierarchy](../../concepts/cards/instruction-hierarchy.md)
- [Roles](../../concepts/cards/roles.md)

## Related chapters

- [01 Instructions That Work](../../books/05-prompt-and-context-engineering/01-instructions-that-work.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
