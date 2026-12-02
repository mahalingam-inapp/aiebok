# Vectors

## Core explanation

Vectors represent objects as numeric arrays so similarity, direction, and composition become computable. They underpin embeddings, attention, and most modern ML pipelines.

## Example

Representing users and items as vectors lets recommendation score candidates with a dot product in milliseconds.

## Check your understanding

Compute dot products for three pairs and verify ordering matches your semantic expectations.

## When to use

Use when answers must cite private or changing documents, identifiers and paraphrases both appear in queries, or model parametric knowledge is insufficient.

## Limits

Skip when a deterministic query, small fixed FAQ, or fine-tuned behavior already meets requirements with lower ops cost.

## Common failure modes

- Recall failure on acronym-heavy or multi-hop questions
- Stale index after document or embedding model change
- Cross-tenant leakage when metadata filters are missing


## Related concepts

- [Entropy](../../concepts/cards/entropy.md)
- [Gradient Descent](../../concepts/cards/gradient-descent.md)
- [Matrix Transformations](../../concepts/cards/matrix-transformations.md)
- [Probability](../../concepts/cards/probability.md)

## Related chapters

- [04 The Mathematics Engineers Need](../../books/01-foundations-of-intelligence/04-the-mathematics-engineers-need.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
