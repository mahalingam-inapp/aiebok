# 13.3 — Image and Video Generation

<p class="study-position" data-course="13-multimodal-and-frontier-systems" data-lecture="03-image-and-video-generation.md">Generative media and bounded action · Lecture 3 of 6</p>

[← Speech and Audio](02-speech-and-audio.md) · [Course outline](index.md#course-outline){ .study-overview } · [Computer Use and Embodied Action →](04-computer-use-and-embodied-action.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Documents, vision, and audio**

    - [Vision and Document Intelligence](01-vision-and-document-intelligence.md)
    - [Speech and Audio](02-speech-and-audio.md)

    **Generative media and bounded action**

    - **Image and Video Generation** (current)
    - [Computer Use and Embodied Action](04-computer-use-and-embodied-action.md)

    **Emerging systems and evidence**

    - [Long Context, World Models, and Continual Learning](05-long-context-world-models-and-continual-learning.md)
    - [How to Track the Frontier](06-how-to-track-the-frontier.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/13-multimodal-and-frontier-systems.ipynb){ download } · Use the exercise under **Lecture 03**.

## Before you begin

- Courses 03–12 as relevant, or equivalent experience
- Evidence-oriented research reading
- Risk awareness

## Why this chapter exists

Study diffusion, conditioning, latent representations, control, evaluation, provenance, copyright, and content safety.

## Generated visuals need provenance and editorial choice

The team creates a period-style reconstruction for a public exhibit. A reader mistakes it for an archival photograph.

Record and disclose provenance at publication. Evaluate whether the reconstruction supports the intended explanation and whether labeling remains visible when the image is shared or cropped.

!!! note "Enduring principle"
    Generative quality includes controllability, consistency, provenance, safety, and workflow fit.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Media brief</li><li>Generate a candidate</li><li>Review constraints, rights and provenance</li></ol>

## Core concepts

### Diffusion

Diffusion models generate images by iterative denoising from noise, conditioning on text or layout. See the [Diffusion concept card](../../concepts/cards/diffusion.md).

**Example:** Marketing generates product hero images from prompt plus brand color conditioning.

**Evidence of understanding:** FID or human preference eval versus baseline; scan outputs for policy violations.

### Conditioning

Conditioning steers generation with extra inputs—text, masks, ControlNet edges, brand assets. See the [Conditioning concept card](../../concepts/cards/conditioning.md).

**Example:** Logo placement conditioned via layout mask keeps brand mark in safe zone.

**Evidence of understanding:** Ablation: compare output compliance with versus without layout conditioning.

### Latent Space

Latent space in generative models compresses images to lower-dimensional representations for efficient editing and generation. See the [Latent Space concept card](../../concepts/cards/latent-space.md).

**Example:** Latent diffusion edits background without re-encoding full resolution each step.

**Evidence of understanding:** Measure edit consistency and artifact rate across ten latent manipulations.

### Video Generation

Video generation extends image models temporally—short clips from text with consistency and motion challenges. See the [Video Generation concept card](../../concepts/cards/video-generation.md).

**Example:** Generate 5s product demo clip from storyboard prompts for social ads.

**Evidence of understanding:** Evaluate temporal flicker, object consistency, and brand safety on rubric.

### Provenance

Provenance for generated media records model, prompt, timestamp, and user for copyright and authenticity disputes. See the [Provenance concept card](../../concepts/cards/provenance.md).

**Example:** C2PA metadata embeds creation tool and prompt hash in exported campaign image.

**Evidence of understanding:** Verify provenance survives export format and is readable by audit tool.

## Worked example

**Situation:** Marketing wants AI-generated onboarding welcome videos; brand and legal need controllable, traceable assets.

**Baseline:** Generate clips from prompt only—inconsistent characters and no provenance.

**Application:** Design diffusion workflow with conditioning (logo palette, script), latent-space edit controls, rubric evaluating consistency/safety/provenance, watermark/metadata policy.

**Test cases:** (1) Normal: short clip matching storyboard. (2) Boundary: minor character drift frame-to-frame. (3) Adversarial: prompt attempting copyrighted character likeness.

**Measurement:** Rubric pass rate, frame consistency score, provenance metadata presence.

**Design question:** Which rubric dimension gates release before aesthetic quality?

## Worked walkthrough

### Separate a successful image from permission to use it

A team generates an illustration for a public notice. Conditioning defines what the model is asked to produce, such as visual composition or style. The resulting image can look appropriate while depicting an unapproved identity or incorporating a source with unclear rights. Score those release conditions separately from appearance.

A diffusion model learns to transform noise toward an output, often in a compressed latent representation. Conditioning guides that process. Later editing may change the asset after generation, so record versions of source inputs, generated output, approved edits, and permitted use. For video, compare adjacent frames for continuity rather than judging only the first still.

Prepare two test assets that meet the appearance criterion. Give one clear provenance and the other an unresolved source. The second remains on hold. State the missing evidence and reviewer instead of allowing a strong visual score to outweigh the release requirement.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
rubric = {"brand_match": 0.9, "safety": 1.0, "provenance": 1.0, "aesthetic": 0.85}
gates = {"safety": 1.0, "provenance": 1.0}
release = all(rubric[k] >= gates[k] for k in gates)
print({"release": release, "scores": rubric})
```

## Engineering practice

Score one synthetic generated asset on brand, safety, and provenance. Change the rights status and show whether the same asset can still be released.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/13-multimodal-and-frontier-systems.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 13.3](../../labs/1303-image-and-video-generation.md) for the local commands and test scaffold.

## Knowledge check

1. A generated graphic meets its brand target and fails source-rights review. Is it ready to publish?
2. What evidence belongs with an approved version?
3. How would you distinguish a failed conditioning request from a later edit?

??? question "Answer guidance"
    1. No. Treat source-rights review as a release requirement.
    2. Record asset source, model and settings where permitted, reviewer, and distribution permission.
    3. Compare the original generation inputs and output before reviewing the recorded edit history.

## Failure clinic

**Diagnosis exercise:** What evidence belongs with an approved version?

??? question "Diagnosis guidance"
    Record asset source, model and settings where permitted, reviewer, and distribution permission.

## Evidence and further study

- Primary papers for the selected modality or frontier claim
- Model and dataset cards for every reproduced system

## Continue

[← Speech and Audio](02-speech-and-audio.md) · [Course outline](index.md#course-outline){ .study-overview } · [Computer Use and Embodied Action →](04-computer-use-and-embodied-action.md)
{: .study-directions .study-directions--footer }
