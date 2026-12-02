# Synthetic Data

## Core explanation

Synthetic data generates training examples via models or rules—useful when real data is scarce but risks model collapse if overused.

## Example

GPT generates varied phrasings of intent labels to augment small classifier set.

## Check your understanding

Compare fine-tune with synthetic augmentation versus real-only on held-out real eval.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Contamination](../../concepts/cards/contamination.md)
- [Data Cards](../../concepts/cards/data-cards.md)
- [Data Curation](../../concepts/cards/data-curation.md)
- [Deduplication](../../concepts/cards/deduplication.md)

## Related chapters

- [03 Dataset Engineering](../../books/11-training-serving-and-ai-operations/03-dataset-engineering.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
