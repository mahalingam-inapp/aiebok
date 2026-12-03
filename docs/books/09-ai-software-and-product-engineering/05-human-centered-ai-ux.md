# 9.5 — Human-Centered AI UX

<p class="study-position" data-course="09-ai-software-and-product-engineering" data-lecture="05-human-centered-ai-ux.md">Experience and value · Lecture 5 of 6</p>

[← Testing AI Systems](04-testing-ai-systems.md) · [Course outline](index.md#course-outline){ .study-overview } · [Experiments, Adoption, and Value →](06-experiments-adoption-and-value.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Discovery and specifications**

    - [Discovering the Right Problem](01-discovering-the-right-problem.md)
    - [Specification-Driven Development](02-specification-driven-development.md)

    **Development and testing**

    - [AI-Native Development Workflow](03-ai-native-development-workflow.md)
    - [Testing AI Systems](04-testing-ai-systems.md)

    **Experience and value**

    - **Human-Centered AI UX** (current)
    - [Experiments, Adoption, and Value](06-experiments-adoption-and-value.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/09-ai-software-and-product-engineering.ipynb){ download } · Use the exercise under **Lecture 05**.

## Before you begin

- Courses 05–08 or equivalent experience
- Software testing
- Product discovery basics

## Why this chapter exists

Design uncertainty, citations, previews, correction, undo, approval, feedback, accessibility, and graceful failure.

## A person needs an escape route

The new screen suggests a confident schedule but hides the reason a shift cannot be filled. A coordinator has to start over to make a manual correction.

Expose uncertain or rejected suggestions with their reason and permit editing in place. Measure recovery time and successful corrections in the pilot, not only whether people turned the feature on.

!!! note "Enduring principle"
    Trust grows from control, evidence, and recoverability—not from confident prose.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Uncertain output</li><li>Show evidence and a next action</li><li>Capture correction or handoff</li></ol>

## Core concepts

### Uncertainty Ux

Uncertainty UX communicates confidence, limits, and alternatives so users calibrate trust. Hiding uncertainty causes overreliance on wrong answers. See the [Uncertainty Ux concept card](../../concepts/cards/uncertainty-ux.md).

**Example:** Show 'I'm not sure—here are sources' instead of definitive tone on weak retrieval.

**Evidence of understanding:** User study: measure appropriate reliance rate with versus without confidence cues.

### Citations

Citations link UI claims to source passages users can verify. They must be accurate, clickable, and adjacent to the supported statement. See the [Citations concept card](../../concepts/cards/citations.md).

**Example:** Refund policy answer includes link jumping to handbook section 4.2.

**Evidence of understanding:** Audit 50 UI citations for precision and broken links monthly.

### Correction

Correction flows let users fix wrong AI outputs and feed improvements—labels, prompts, or models. Without correction, errors repeat silently. See the [Correction concept card](../../concepts/cards/correction.md).

**Example:** Thumbs-down on answer captures expected response for eval set addition.

**Evidence of understanding:** Track correction rate and time-to-incorporate into eval or training.

### Undo

Undo reverses AI-initiated or AI-assisted actions within a safe window. It is essential when actions affect user data or send communications. See the [Undo concept card](../../concepts/cards/undo.md).

**Example:** Auto-drafted email can be undone for 30 seconds before SMTP send.

**Evidence of understanding:** Verify undo restores prior state exactly on ten action types.

### Accessibility

Accessibility ensures AI features work with screen readers, keyboard navigation, and assistive tech—not only visual chat UIs. See the [Accessibility concept card](../../concepts/cards/accessibility.md).

**Example:** Streaming tokens must announce sensibly; citation links need accessible labels.

**Evidence of understanding:** Run WCAG-oriented audit on primary AI flows and fix P1 issues before launch.

## Worked example

**Situation:** New hires trust the assistant's confident tone; a wrong access grant is hard to undo.

**Baseline:** Chat bubble streams answer with no preview or undo.

**Application:** Prototype high-risk flow: show policy evidence preview, require explicit approval, offer undo window, surface uncertainty, log corrections for feedback.

**Test cases:** (1) Normal: low-risk FAQ with citation. (2) Boundary: medium-risk suggestion needing confirm. (3) Adversarial: user rapidly confirms without reading preview.

**Measurement:** Mistake rate, time-on-preview, undo usage, accessibility audit score.

**Design question:** What UX pattern reduces irreversible confirmations without blocking flow entirely?

## Worked walkthrough

### Put the evidence at the point of decision

A reviewer is about to approve a drafted notice. Place the cited deadline next to the wording that depends on it. If the record gives a date and no time, show what is confirmed and what remains unknown. A source link far below the button is unlikely to help someone understand which claim will affect recipients.

When an action changes state, describe the target and consequence before confirmation. For a draft, an edit or undo may be possible. If a notice has already been published, an explanatory correction is a distinct operation and needs ownership. A prompt cannot substitute for a usable cancel path.

Test the interface with a keyboard and with a realistic wrong claim. Check whether the reviewer can find the supporting text, catch the mistake, and stop the action. Measure time including review and correction. Displaying uncertainty is useful when it gives a person a concrete way to decide.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
risk = "high"
ux = {"preview": True, "approval": risk == "high", "undo_sec": 30 if risk == "high" else 0}
print(ux)
```

## Engineering practice

Sketch a confirmation panel for one proposed change. Show its exact target and source, a cancel path, and either undo or a clear explanation that the effect is permanent.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/09-ai-software-and-product-engineering.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 9.5](../../labs/0905-human-centered-ai-ux.md) for the local commands and test scaffold.

## Knowledge check

1. A user is about to approve a generated record. Where should they see supporting evidence?
2. If the action cannot be undone, what should the interface expose before confirmation?
3. What could a usability test record?

??? question "Answer guidance"
    1. Place it next to the claim and approval decision.
    2. The precise effect, target, and relevant uncertainty. Offer review or cancel before applying it.
    3. Whether users catch a plausible error and can reverse or stop the action without help.

## Failure clinic

**Diagnosis exercise:** If the action cannot be undone, what should the interface expose before confirmation?

??? question "Diagnosis guidance"
    The precise effect, target, and relevant uncertainty. Offer review or cancel before applying it.

## Evidence and further study

- Repository contribution and test documentation
- Architecture Decision Record guidance and product experiment literature

## Continue

[← Testing AI Systems](04-testing-ai-systems.md) · [Course outline](index.md#course-outline){ .study-overview } · [Experiments, Adoption, and Value →](06-experiments-adoption-and-value.md)
{: .study-directions .study-directions--footer }
