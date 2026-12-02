# Discourse

## Core explanation

Discourse connects sentences across turns and documents—coreference, topic continuity, rhetorical structure. Long interactions fail when each turn is processed in isolation.

## Example

'It' in turn three refers to the outage mentioned in turn one only if discourse state is preserved.

## Check your understanding

Run a coreference test set and report F1 on pronouns spanning three or more turns.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Ambiguity](../../concepts/cards/ambiguity.md)
- [Pragmatics](../../concepts/cards/pragmatics.md)
- [Semantics](../../concepts/cards/semantics.md)
- [Syntax](../../concepts/cards/syntax.md)

## Related chapters

- [01 Why Language Is Hard](../../books/03-language-and-representation/01-why-language-is-hard.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
