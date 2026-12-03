# 13.1 — Vision and Document Intelligence

<p class="study-position" data-course="13-multimodal-and-frontier-systems" data-lecture="01-vision-and-document-intelligence.md">Documents, vision, and audio · Lecture 1 of 6</p>

[Course outline](index.md#course-outline){ .study-overview } · [Speech and Audio →](02-speech-and-audio.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Documents, vision, and audio**

    - **Vision and Document Intelligence** (current)
    - [Speech and Audio](02-speech-and-audio.md)

    **Generative media and bounded action**

    - [Image and Video Generation](03-image-and-video-generation.md)
    - [Computer Use and Embodied Action](04-computer-use-and-embodied-action.md)

    **Emerging systems and evidence**

    - [Long Context, World Models, and Continual Learning](05-long-context-world-models-and-continual-learning.md)
    - [How to Track the Frontier](06-how-to-track-the-frontier.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/13-multimodal-and-frontier-systems.ipynb){ download } · Use the exercise under **Lecture 01**.

## Before you begin

- Courses 03–12 as relevant, or equivalent experience
- Evidence-oriented research reading
- Risk awareness

## Why this chapter exists

Understand image representations, vision-language models, OCR, layout, tables, charts, spatial relationships, and provenance.

## Two lines can become one wrong record

A faded form places a name above its address. The vision system reads the lines correctly but attaches the address to the neighboring record.

Evaluate field extraction and record association separately. Preserve page and region references so reviewers can inspect low-confidence mappings rather than only correcting text.

!!! note "Enduring principle"
    Preserve spatial structure and provenance when converting visual documents into model context.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Document image</li><li>Extract fields and locations</li><li>Validate schema and field evidence</li></ol>

## Core concepts

### Vision Encoders

Vision encoders map images to embeddings or tokens for multimodal models—ViT, CLIP-style architectures. See the [Vision Encoders concept card](../../concepts/cards/vision-encoders.md).

**Example:** Chart screenshot encoded to tokens fused with text question about Q3 revenue trend.

**Evidence of understanding:** Compare OCR-plus-text baseline versus vision encoder on chart QA accuracy.

### OCR

OCR extracts text from scanned images and photos, introducing recognition errors that propagate to chunks and answers. Confidence scores help gate low-quality extractions. See the [OCR concept card](../../concepts/cards/ocr.md).

**Example:** Scanned contracts with skewed pages need deskew preprocessing before OCR.

**Evidence of understanding:** Report word-error rate on ten scanned pages and abstain when mean confidence < threshold.

### Layout Models

Layout models detect reading order, tables, figures, and headings in documents beyond raw OCR boxes. See the [Layout Models concept card](../../concepts/cards/layout-models.md).

**Example:** Invoice layout model separates line items table from footer terms for field extraction.

**Evidence of understanding:** Evaluate field F1 with layout-aware parsing versus OCR-only on 50 document layouts.

### Document Ai

Document AI pipelines combine OCR, layout, extraction, and validation for structured data from unstructured files. See the [Document Ai concept card](../../concepts/cards/document-ai.md).

**Example:** Extract vendor, line items, tax from PDF invoices into ERP JSON with confidence scores.

**Evidence of understanding:** Report field-level accuracy and human review rate on production document sample.

### Visual Grounding

Visual grounding links language to regions or objects in images—pointing, bounding boxes, UI elements. See the [Visual Grounding concept card](../../concepts/cards/visual-grounding.md).

**Example:** Model clicks 'Submit' button coordinates in screenshot for computer-use agent.

**Evidence of understanding:** Measure grounding accuracy IoU on labeled UI element dataset.

## Worked example

**Situation:** A document system must combine tables, charts, and text without losing source provenance for compliance audits.

**Baseline:** OCR plain text dump—table cells merge, chart values lost.

**Application:** Pipeline with layout detection, OCR confidence per block, table structure recovery, vision-language model for chart reading, store bounding boxes and page IDs with extracted fields.

**Test cases:** (1) Normal: digital PDF table. (2) Boundary: skewed scan 80% OCR confidence. (3) Adversarial: chart image with misleading axis scale.

**Measurement:** Field-level F1, page-level citation accuracy, provenance completeness.

**Design question:** When must human review gate fields below OCR confidence threshold?

## Worked walkthrough

### Preserve the row next to the extracted amount

A scanned table lists 75 in one category and 45 in the next. OCR may read both numbers correctly and still lose their association with the row labels. A layout-aware pipeline should record the field name, value, page, row or bounding region, and source revision.

Try the same extraction when the intended row is partially obscured. A confidence check can route the result to review, but confidence is not evidence that a particular amount came from the right place. Show the original crop to a reviewer so they can distinguish a digit error from a row-selection error.

Measure field accuracy and source accuracy separately on a few realistic examples. A reading that outputs the right total but cites a different row fails provenance. For an uncertain value, an explicit review outcome is preferable to a rounded guess.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
blocks = [
    {"type": "table", "text": "PTO cap 240", "page": 3, "confidence": 0.96},
    {"type": "chart", "text": "headcount trend", "page": 4, "confidence": 0.71},
]
THRESH = 0.85
for b in blocks:
    print(b["type"], "auto_extract:", b["confidence"] >= THRESH)
```

## Engineering practice

Use a synthetic two-row table and extract one amount with a page and region. Add a wrong-row fixture and show how a reviewer detects it.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/13-multimodal-and-frontier-systems.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 13.1](../../labs/1301-vision-and-document-intelligence.md) for the local commands and test scaffold.

## Knowledge check

1. An OCR transcript includes 75 and 45 from adjacent table rows. What additional information distinguishes them?
2. Why preserve page and bounding information in an extracted record?
3. What should the pipeline do with a low-confidence amount?

??? question "Answer guidance"
    1. Preserve row, column, and associated field labels.
    2. A reviewer can locate the original evidence and detect layout errors.
    3. Route it for review and include the source location without silently asserting the value.

## Failure clinic

**Diagnosis exercise:** Why preserve page and bounding information in an extracted record?

??? question "Diagnosis guidance"
    A reviewer can locate the original evidence and detect layout errors.

## Evidence and further study

- Primary papers for the selected modality or frontier claim
- Model and dataset cards for every reproduced system

## Continue

[Course outline](index.md#course-outline){ .study-overview } · [Speech and Audio →](02-speech-and-audio.md)
{: .study-directions .study-directions--footer }
