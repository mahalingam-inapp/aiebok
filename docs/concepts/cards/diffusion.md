# Diffusion

## Core explanation

Diffusion models generate images by iterative denoising from noise, conditioning on text or layout.

## Example

Marketing generates product hero images from prompt plus brand color conditioning.

## Check your understanding

FID or human preference eval versus baseline; scan outputs for policy violations.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Conditioning](../../concepts/cards/conditioning.md)
- [Latent Space](../../concepts/cards/latent-space.md)
- [Provenance](../../concepts/cards/provenance.md)
- [Video Generation](../../concepts/cards/video-generation.md)

## Related chapters

- [03 Image And Video Generation](../../books/13-multimodal-and-frontier-systems/03-image-and-video-generation.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
