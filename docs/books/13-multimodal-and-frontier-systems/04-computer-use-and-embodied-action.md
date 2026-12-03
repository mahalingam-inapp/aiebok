# 13.4 — Computer Use and Embodied Action

<p class="study-position" data-course="13-multimodal-and-frontier-systems" data-lecture="04-computer-use-and-embodied-action.md">Generative media and bounded action · Lecture 4 of 6</p>

[← Image and Video Generation](03-image-and-video-generation.md) · [Course outline](index.md#course-outline){ .study-overview } · [Long Context, World Models, and Continual Learning →](05-long-context-world-models-and-continual-learning.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Documents, vision, and audio**

    - [Vision and Document Intelligence](01-vision-and-document-intelligence.md)
    - [Speech and Audio](02-speech-and-audio.md)

    **Generative media and bounded action**

    - [Image and Video Generation](03-image-and-video-generation.md)
    - **Computer Use and Embodied Action** (current)

    **Emerging systems and evidence**

    - [Long Context, World Models, and Continual Learning](05-long-context-world-models-and-continual-learning.md)
    - [How to Track the Frontier](06-how-to-track-the-frontier.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/13-multimodal-and-frontier-systems.ipynb){ download } · Use the exercise under **Lecture 04**.

## Before you begin

- Courses 03–12 as relevant, or equivalent experience
- Evidence-oriented research reading
- Risk awareness

## Why this chapter exists

Model perception–action loops, UI grounding, coordinate and semantic actions, recovery, permissions, and physical-world constraints.

## A visible button can still change a real record

An experimental tool proposes editing an archive entry after spotting an apparent typo. The field may contain the historical spelling that curators need to keep.

Make inspection read-only by default. Put the proposed change and supporting evidence in front of an authorized reviewer. Check recoverability and expected state before applying an approved edit.

!!! note "Enduring principle"
    Acting through interfaces adds uncertainty and irreversible side effects to ordinary agent loops.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Observed state</li><li>Propose an interface action</li><li>Validate against allowed scope</li><li>Verify outcome</li></ol>

## Core concepts

### Computer Use

Computer use agents perceive screens and emit mouse/keyboard actions to complete software tasks. See the [Computer Use concept card](../../concepts/cards/computer-use.md).

**Example:** Agent fills expense form in internal web app from receipt image with confirmation gates.

**Evidence of understanding:** Task success rate on sandboxed UI benchmark with zero unauthorized actions.

### Visual Grounding

Visual grounding links language to regions or objects in images—pointing, bounding boxes, UI elements. See the [Visual Grounding concept card](../../concepts/cards/visual-grounding.md).

**Example:** Model clicks 'Submit' button coordinates in screenshot for computer-use agent.

**Evidence of understanding:** Measure grounding accuracy IoU on labeled UI element dataset.

### Action Spaces

Action spaces define allowed agent operations—click, type, scroll, API call—with granularity affecting reliability. See the [Action Spaces concept card](../../concepts/cards/action-spaces.md).

**Example:** Semantic actions ('open_settings') beat raw coordinates when UI reskins change layout.

**Evidence of understanding:** Compare success rate semantic versus coordinate actions after UI theme change.

### Recovery

Recovery restores consistent state after crashes, tool failures, or partial commits. It requires durable checkpoints and compensating actions. See the [Recovery concept card](../../concepts/cards/recovery.md).

**Example:** After payment timeout, recovery verifies ledger state before retry or refund.

**Evidence of understanding:** Inject crash at each step and verify recovery reaches consistent terminal state.

### Robotics Interfaces

Robotics interfaces connect AI planners to sensors and actuators with safety interlocks and real-time constraints. See the [Robotics Interfaces concept card](../../concepts/cards/robotics-interfaces.md).

**Example:** Warehouse robot API accepts move commands only within geofenced zones with E-stop.

**Evidence of understanding:** Simulate estop latency and command rejection outside safety envelope.

## Worked example

**Situation:** Prototype automates browser-based benefits enrollment; wrong click is hard to reverse.

**Baseline:** Agent clicks immediately from model coordinates—misclicks enroll wrong plan.

**Application:** Design computer-use loop with UI grounding, semantic action targets (button labels not raw x,y), confirmation for irreversible steps, recovery path on layout change.

**Test cases:** (1) Normal: stable form fill. (2) Boundary: dynamic DOM reload mid-task. (3) Adversarial: deceptive button labels ("No" means confirm).

**Measurement:** Task success, misclick rate, recovery success, human confirmation bypass attempts.

**Design question:** When are coordinate actions unacceptable compared to semantic targeting?

## Worked walkthrough

### Keep the observed interface separate from the authorized action

A mock administrative interface moves a confirmation button after a redesign. A replay based on stored coordinates now points to an unrelated option. Resolve a control using current labels or structure and confirm both the page and target record before proposing a state change.

Describe the action to the approver in terms of its effect. An internal preview and a write to a shared record have different consequences. If communication fails after the write was requested, look for the new state or a durable result before repeating it. Record an explicit unresolved outcome if the destination cannot be checked.

For physical interfaces, observation latency and safe stopping become part of the contract. Use a simulator or bounded fixture to exercise those states. Test a moved control, an unavailable target, and an unexpected outcome without allowing the demonstration to affect real accounts or equipment.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
actions = [
    {"type": "click_semantic", "target": "Submit enrollment", "risk": "high"},
    {"type": "click_xy", "x": 120, "y": 400, "risk": "high"},
]
for a in actions:
    needs_confirm = a["risk"] == "high"
    print(a["type"], "confirm:", needs_confirm)
```

## Engineering practice

On a mock interface, specify a reversible preview and a state-changing confirmation. Show what information an approver sees and when an interrupted effect can be retried.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/13-multimodal-and-frontier-systems.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 13.4](../../labs/1304-computer-use-and-embodied-action.md) for the local commands and test scaffold.

## Knowledge check

1. A confirmation screen moves after a UI redesign. Should a dry-run harness replay saved coordinates?
2. What should happen before a synthetic confirmation would change state?
3. How can recovery avoid repeating an already completed action?

??? question "Answer guidance"
    1. No. Resolve the intended control again using its label or structure and verify the page.
    2. Show the target and proposed action, require explicit approval, and record the outcome.
    3. Inspect the resulting state or use a durable idempotency key before retrying.

## Failure clinic

**Diagnosis exercise:** What should happen before a synthetic confirmation would change state?

??? question "Diagnosis guidance"
    Show the target and proposed action, require explicit approval, and record the outcome.

## Evidence and further study

- Primary papers for the selected modality or frontier claim
- Model and dataset cards for every reproduced system

## Continue

[← Image and Video Generation](03-image-and-video-generation.md) · [Course outline](index.md#course-outline){ .study-overview } · [Long Context, World Models, and Continual Learning →](05-long-context-world-models-and-continual-learning.md)
{: .study-directions .study-directions--footer }
