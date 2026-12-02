# Knowledge Freshness

## Core explanation

Knowledge freshness measures how current stored facts are relative to the real world. Stale indexes cause confident wrong answers until re-ingestion catches up.

## Example

A travel policy updated yesterday is invisible if the index last synced last month.

## Check your understanding

Track max document age in retrieved sets and alert when any source exceeds SLA staleness.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Fine Tuning](../../concepts/cards/fine-tuning.md)
- [Grounding](../../concepts/cards/grounding.md)
- [Retrieval](../../concepts/cards/retrieval.md)
- [Structured Data](../../concepts/cards/structured-data.md)

## Related chapters

- [01 Knowledge Outside The Model](../../books/06-knowledge-and-retrieval-systems/01-knowledge-outside-the-model.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
