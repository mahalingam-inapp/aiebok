# Freshness

## Core explanation

Freshness policies define acceptable document age, re-ingest cadence, and TTL for cached answers. Regulated domains often require sub-daily updates for policy corpora.

## Example

Benefits enrollment answers must exclude documents marked superseded after open enrollment ends.

## Check your understanding

Reject or downgrade chunks where ingest_timestamp exceeds freshness SLA for the topic.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Adaptive Rag](../../concepts/cards/adaptive-rag.md)
- [Authorization](../../concepts/cards/authorization.md)
- [Graph Rag](../../concepts/cards/graph-rag.md)
- [Multi Hop Retrieval](../../concepts/cards/multi-hop-retrieval.md)

## Related chapters

- [06 Advanced And Enterprise Rag](../../books/06-knowledge-and-retrieval-systems/06-advanced-and-enterprise-rag.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
