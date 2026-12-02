# Metadata Filtering

## Core explanation

Metadata filtering restricts vector or lexical search by tenant, date, permission, or document type before or after similarity scoring. It enforces policy and improves precision.

## Example

Searching only documents where tenant_id matches and effective_date ≤ today prevents cross-customer leakage.

## Check your understanding

Run ten queries with filters and confirm zero results violate authorization metadata.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Ann Indexes](../../concepts/cards/ann-indexes.md)
- [Cosine Similarity](../../concepts/cards/cosine-similarity.md)
- [Dot Product](../../concepts/cards/dot-product.md)
- [Nearest Neighbors](../../concepts/cards/nearest-neighbors.md)

## Related chapters

- [05 Similarity And Vector Search](../../books/03-language-and-representation/05-similarity-and-vector-search.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
