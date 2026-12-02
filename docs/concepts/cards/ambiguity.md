# Ambiguity

## Core explanation

Ambiguity arises when the same text supports multiple interpretations without disambiguating context. Production systems need clarification, abstention, or retrieval—not forced guesses.

## Example

'Reset my password' versus 'reset the server password' differ by scope; missing context causes wrong runbooks.

## Check your understanding

Collect ten ambiguous user queries and measure how often the system asks clarifying questions.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Discourse](../../concepts/cards/discourse.md)
- [Pragmatics](../../concepts/cards/pragmatics.md)
- [Semantics](../../concepts/cards/semantics.md)
- [Syntax](../../concepts/cards/syntax.md)

## Related chapters

- [01 Why Language Is Hard](../../books/03-language-and-representation/01-why-language-is-hard.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
