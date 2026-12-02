# Visual Grounding

## Core explanation

Visual grounding links language to regions or objects in images—pointing, bounding boxes, UI elements.

## Example

Model clicks 'Submit' button coordinates in screenshot for computer-use agent.

## Check your understanding

Measure grounding accuracy IoU on labeled UI element dataset.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Action Spaces](../../concepts/cards/action-spaces.md)
- [Computer Use](../../concepts/cards/computer-use.md)
- [Document Ai](../../concepts/cards/document-ai.md)
- [Layout Models](../../concepts/cards/layout-models.md)

## Related chapters

- [01 Vision And Document Intelligence](../../books/13-multimodal-and-frontier-systems/01-vision-and-document-intelligence.md)
- [04 Computer Use And Embodied Action](../../books/13-multimodal-and-frontier-systems/04-computer-use-and-embodied-action.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
