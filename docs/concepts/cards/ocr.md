# Ocr

## Core explanation

OCR extracts text from scanned images and photos, introducing recognition errors that propagate to chunks and answers. Confidence scores help gate low-quality extractions.

## Example

Scanned contracts with skewed pages need deskew preprocessing before OCR.

## Check your understanding

Report word-error rate on ten scanned pages and abstain when mean confidence < threshold.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Chunking](../../concepts/cards/chunking.md)
- [Document Ai](../../concepts/cards/document-ai.md)
- [Layout Models](../../concepts/cards/layout-models.md)
- [Metadata](../../concepts/cards/metadata.md)

## Related chapters

- [02 Document Ingestion](../../books/06-knowledge-and-retrieval-systems/02-document-ingestion.md)
- [01 Vision And Document Intelligence](../../books/13-multimodal-and-frontier-systems/01-vision-and-document-intelligence.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
