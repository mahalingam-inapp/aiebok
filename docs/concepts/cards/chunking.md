# Chunking

## Core explanation

Chunking splits documents into index units sized for retrieval precision and generation context. Boundaries should respect sections, not arbitrary token counts alone.

## Example

Splitting mid-table separates headers from values, producing useless retrieval hits.

## Check your understanding

Compare recall@5 with fixed-size versus section-aware chunking on table-heavy docs.

## When to use

Use when answers must cite private or changing documents, identifiers and paraphrases both appear in queries, or model parametric knowledge is insufficient.

## Limits

Skip when a deterministic query, small fixed FAQ, or fine-tuned behavior already meets requirements with lower ops cost.

## Common failure modes

- Recall failure on acronym-heavy or multi-hop questions
- Stale index after document or embedding model change
- Cross-tenant leakage when metadata filters are missing


## Related concepts

- [Metadata](../../concepts/cards/metadata.md)
- [Ocr](../../concepts/cards/ocr.md)
- [Parsing](../../concepts/cards/parsing.md)
- [Provenance](../../concepts/cards/provenance.md)

## Related chapters

- [02 Document Ingestion](../../books/06-knowledge-and-retrieval-systems/02-document-ingestion.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
