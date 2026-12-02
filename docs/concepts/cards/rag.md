# Rag

## Core explanation

Retrieval-augmented generation retrieves external evidence at query time and conditions generation on it.

## Example

HR assistant retrieves current travel policy and refuses when no supporting document exists.

## Check your understanding

Evaluate retrieval recall and answer faithfulness separately before end-to-end judgment.

## When to use

Use when answers must cite private or changing documents, identifiers and paraphrases both appear in queries, or model parametric knowledge is insufficient.

## Limits

Skip when a deterministic query, small fixed FAQ, or fine-tuned behavior already meets requirements with lower ops cost.

## Common failure modes

- Recall failure on acronym-heavy or multi-hop questions
- Stale index after document or embedding model change
- Cross-tenant leakage when metadata filters are missing


## Related concepts

- [Behavior Versus Knowledge](../../concepts/cards/behavior-versus-knowledge.md)
- [Fine Tuning](../../concepts/cards/fine-tuning.md)
- [Model Selection](../../concepts/cards/model-selection.md)
- [Prompting](../../concepts/cards/prompting.md)

## Related chapters

- [01 Choosing Adaptation](../../books/11-training-serving-and-ai-operations/01-choosing-adaptation.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
