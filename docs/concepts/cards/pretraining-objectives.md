# Pretraining Objectives

## Core explanation

Pretraining objectives define self-supervised targets—causal LM, masked LM, denoising—that shape what models learn from raw text. Objective choice affects bidirectionality and use cases.

## Example

Causal LM suits generation; masked LM suits understanding tasks before fine-tuning.

## Check your understanding

Compare downstream task scores after pretraining two small models with different objectives.

## When to use

Use when behavior must change systematically across many examples and prompts alone cannot reach quality or format targets.

## Limits

Skip when RAG, better prompts, or routing fix the gap with less regression risk.

## Common failure modes

- Overfitting small curated sets
- Catastrophic forgetting of general capabilities
- Train-serve skew from preprocessing differences


## Related concepts

- [Checkpoints](../../concepts/cards/checkpoints.md)
- [Data Mixtures](../../concepts/cards/data-mixtures.md)
- [Mixture Of Experts](../../concepts/cards/mixture-of-experts.md)
- [Scaling Laws](../../concepts/cards/scaling-laws.md)

## Related chapters

- [04 Training Foundation Models](../../books/04-transformers-and-foundation-models/04-training-foundation-models.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
