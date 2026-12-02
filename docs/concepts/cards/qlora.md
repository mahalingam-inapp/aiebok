# Qlora

## Core explanation

QLoRA combines quantization of base weights with LoRA adapters for fine-tuning on consumer GPUs.

## Example

Fine-tune 13B on single 24GB card using 4-bit base plus LoRA adapters.

## Check your understanding

Document quantization config and compare quality versus full-precision LoRA baseline.

## When to use

Use when behavior must change systematically across many examples and prompts alone cannot reach quality or format targets.

## Limits

Skip when RAG, better prompts, or routing fix the gap with less regression risk.

## Common failure modes

- Overfitting small curated sets
- Catastrophic forgetting of general capabilities
- Train-serve skew from preprocessing differences


## Related concepts

- [Distillation](../../concepts/cards/distillation.md)
- [Dpo](../../concepts/cards/dpo.md)
- [Lora](../../concepts/cards/lora.md)
- [Sft](../../concepts/cards/sft.md)

## Related chapters

- [02 Post Training Methods](../../books/11-training-serving-and-ai-operations/02-post-training-methods.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
