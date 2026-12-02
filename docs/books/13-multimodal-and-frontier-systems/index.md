# Multimodal and Frontier Systems

Technical course 13 · 3 sections · 6 lectures · 10–12 hours of lecture and practice time, plus the project

Understand multimodal pipelines and evaluate emerging AI capabilities through enduring principles and evidence.

[Start the first lecture](01-vision-and-document-intelligence.md){ .md-button .md-button--primary .study-start data-course="13-multimodal-and-frontier-systems" }
[Download the course notebook](../../assets/notebooks/13-multimodal-and-frontier-systems.ipynb){ .md-button download }

## Practice case · The records that weren’t written for a model

A public archive lets researchers search handwritten forms, meeting recordings, and plain-text transcripts. Elise, the archivist, notices that one exhibit is overrepresented because its pages scan cleanly and its speakers use standard studio audio. The team wants useful discovery while letting users see where evidence is uncertain or incomplete.

This fictional case continues through the lectures.

For a documented comparison, read [Who gets left out of a transcript?](../../casebook/speech-recognition.md).

## Entry prerequisites

- Courses 03–12 as relevant, or equivalent experience
- Evidence-oriented research reading
- Risk awareness

## Course outline

### Documents, vision, and audio

- [01 · Vision and Document Intelligence](01-vision-and-document-intelligence.md){ .study-lecture data-lecture="01-vision-and-document-intelligence.md" }
- [02 · Speech and Audio](02-speech-and-audio.md){ .study-lecture data-lecture="02-speech-and-audio.md" }

**Checkpoint**

Annotate one extracted document field with a page reference and one speech result with a time range.

??? success "Compare your answer"
    Use a page and region for the extracted table value and start and end times for the audio span. Include enough information for a reviewer to find each one.

### Generative media and bounded action

- [03 · Image and Video Generation](03-image-and-video-generation.md){ .study-lecture data-lecture="03-image-and-video-generation.md" }
- [04 · Computer Use and Embodied Action](04-computer-use-and-embodied-action.md){ .study-lecture data-lecture="04-computer-use-and-embodied-action.md" }

**Checkpoint**

Define one review gate for a generated asset and one approval condition for an irreversible action.

??? success "Compare your answer"
    A public asset needs an approved source and intended use. A state-changing interface action needs an approver who sees the exact target and effect.

### Emerging systems and evidence

- [05 · Long Context, World Models, and Continual Learning](05-long-context-world-models-and-continual-learning.md){ .study-lecture data-lecture="05-long-context-world-models-and-continual-learning.md" }
- [06 · How to Track the Frontier](06-how-to-track-the-frontier.md){ .study-lecture data-lecture="06-how-to-track-the-frontier.md" }

**Checkpoint**

Write a falsifiable claim about a new capability and define the baseline and evidence needed.

??? success "Compare your answer"
    Choose a claim with units and a comparison, such as lower error at equal per-request budget. Freeze the input set and state which result would refute it.

## Notebook workshop

Inspect provenance and the confidence gate on the bundled evidence. Propose a separate review rule for records where confidence is unavailable.

Only evidence above the confidence threshold is emitted, and every output retains source, page, and modality. The notebook includes the workshop and its checks. [Course code sample](../../code-samples/13-multimodal-provenance.py) · [Notebook setup](../../labs/notebooks/index.md)

<span id="book-project"></span>

## Course project

### Start here

Use the workbook's sample fields and confidence checks. Add a table value from the wrong row and a low-confidence transcript span. [Download the course notebook](../../assets/notebooks/13-multimodal-and-frontier-systems.ipynb){ download }.

### What to submit

Submit an evidence table for document and audio outputs, a review gate, and a small evaluation of one claim using a baseline and a controlled change.

### How to check your work

Each accepted field has a page or time locator. An incorrectly sourced value and an ambiguous span go to review. State which conclusions come from fixtures and which still need a real benchmark.

## Suggested three-week schedule

- **Week 1:** Complete the first section and its checkpoint.
- **Week 2:** Complete the second section and start the project.
- **Week 3:** Complete the final section and the notebook workshop. Evaluate and review the project.

## Self-review

- Compare your lecture and section answers with the supplied guidance.
- Run the notebook workshop and save the output for the original and changed case.
- Use the course project's checks to review your submission. Include a case where your approach fails or needs a handoff.

## Anchor readings

- Primary papers for the selected modality or frontier claim
- Model and dataset cards for every reproduced system

[All courses](../../courses/index.md) · [Learning paths](../../getting-started/learning-paths/index.md)
