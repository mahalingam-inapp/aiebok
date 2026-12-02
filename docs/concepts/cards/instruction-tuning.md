# Instruction Tuning

## Core explanation

Instruction tuning fine-tunes models on prompt–response pairs covering diverse tasks, improving zero-shot instruction following. It shapes helpfulness and format compliance.

## Example

After instruction tuning, models follow 'respond in JSON' without task-specific fine-tuning.

## Check your understanding

Compare instruction-following score on 50 held-out prompts before and after tuning.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Model Routing](../../concepts/cards/model-routing.md)
- [Multimodal Models](../../concepts/cards/multimodal-models.md)
- [Open Weights](../../concepts/cards/open-weights.md)
- [Reasoning Models](../../concepts/cards/reasoning-models.md)

## Related chapters

- [06 Model Families And Selection](../../books/04-transformers-and-foundation-models/06-model-families-and-selection.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
