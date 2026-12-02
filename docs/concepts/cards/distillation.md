# Distillation

## Core explanation

Distillation trains smaller student models to mimic larger teachers, trading capability for cost and speed.

## Example

Student classifier matches teacher on 95% of eval at 5× lower latency.

## Check your understanding

Measure student versus teacher gap on full eval and acceptable degradation threshold.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Dpo](../../concepts/cards/dpo.md)
- [Lora](../../concepts/cards/lora.md)
- [Qlora](../../concepts/cards/qlora.md)
- [Sft](../../concepts/cards/sft.md)

## Related chapters

- [02 Post Training Methods](../../books/11-training-serving-and-ai-operations/02-post-training-methods.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
