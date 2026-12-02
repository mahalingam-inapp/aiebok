# Retrieval Metrics

## Core explanation

Retrieval metrics—recall@k, MRR, nDCG—measure candidate set quality before generation sees it.

## Example

High recall@20 with poor faithfulness suggests generation issue, not retrieval.

## Check your understanding

Report recall@5, @10, @20 on fixed query set each index version.

## When to use

Use when answers must cite private or changing documents, identifiers and paraphrases both appear in queries, or model parametric knowledge is insufficient.

## Limits

Skip when a deterministic query, small fixed FAQ, or fine-tuned behavior already meets requirements with lower ops cost.

## Common failure modes

- Recall failure on acronym-heavy or multi-hop questions
- Stale index after document or embedding model change
- Cross-tenant leakage when metadata filters are missing


## Related concepts

- [Component Evals](../../concepts/cards/component-evals.md)
- [End To End Evals](../../concepts/cards/end-to-end-evals.md)
- [Faithfulness](../../concepts/cards/faithfulness.md)
- [Tool Success](../../concepts/cards/tool-success.md)

## Related chapters

- [03 Evaluation By System Stage](../../books/10-evaluation-safety-and-governance/03-evaluation-by-system-stage.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
