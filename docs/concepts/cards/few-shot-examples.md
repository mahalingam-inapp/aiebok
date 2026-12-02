# Few Shot Examples

## Core explanation

Few-shot examples demonstrate desired input–output patterns inside the prompt. They help format and tone but consume tokens and can overfit demo patterns.

## Example

Three invoice extraction examples teach field boundaries better than prose instructions alone.

## Check your understanding

Compare accuracy with zero, three, and ten shots on held-out invoices.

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
- [Instruction Hierarchy](../../concepts/cards/instruction-hierarchy.md)
- [Roles](../../concepts/cards/roles.md)

## Related chapters

- [01 Instructions That Work](../../books/05-prompt-and-context-engineering/01-instructions-that-work.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
