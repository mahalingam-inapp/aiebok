# Long Context

## Core explanation

Long context models attend to hundred-thousand-plus tokens in one window—reducing need for retrieval but not eliminating cost or lost-in-middle effects.

## Example

Pasting entire contract for QA works until cost and middle-section attention degrade answers.

## Check your understanding

Compare long-context versus RAG on 50 questions requiring distant clause lookup.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Continual Learning](../../concepts/cards/continual-learning.md)
- [Memory](../../concepts/cards/memory.md)
- [Test Time Adaptation](../../concepts/cards/test-time-adaptation.md)
- [World Models](../../concepts/cards/world-models.md)

## Related chapters

- [05 Long Context World Models And Continual Learning](../../books/13-multimodal-and-frontier-systems/05-long-context-world-models-and-continual-learning.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
