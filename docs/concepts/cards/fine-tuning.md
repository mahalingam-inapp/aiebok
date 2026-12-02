# Fine Tuning

## Core explanation

Fine-tuning adapts pretrained weights with supervised or preference data when prompts and RAG cannot stabilize behavior. It trades generality and ops simplicity for targeted changes.

## Example

Support tone and escalation policy may need SFT when prompts drift across thousands of ticket types.

## Check your understanding

Compare fine-tuned and prompt-only models on held-out behavioral eval with rollback plan.

## When to use

Use when behavior must change systematically across many examples and prompts alone cannot reach quality or format targets.

## Limits

Skip when RAG, better prompts, or routing fix the gap with less regression risk.

## Common failure modes

- Overfitting small curated sets
- Catastrophic forgetting of general capabilities
- Train-serve skew from preprocessing differences


## Related concepts

- [Behavior Versus Knowledge](../../concepts/cards/behavior-versus-knowledge.md)
- [Grounding](../../concepts/cards/grounding.md)
- [Knowledge Freshness](../../concepts/cards/knowledge-freshness.md)
- [Model Selection](../../concepts/cards/model-selection.md)

## Related chapters

- [01 Knowledge Outside The Model](../../books/06-knowledge-and-retrieval-systems/01-knowledge-outside-the-model.md)
- [01 Choosing Adaptation](../../books/11-training-serving-and-ai-operations/01-choosing-adaptation.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
