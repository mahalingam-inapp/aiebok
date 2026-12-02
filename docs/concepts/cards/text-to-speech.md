# Text To Speech

## Core explanation

Text-to-speech synthesizes natural audio from text with voice, prosody, and latency trade-offs.

## Example

IVR reads dynamic account balance with consistent brand voice under 500ms first byte.

## Check your understanding

MOS evaluation and latency p95 on 50 test phrases monthly.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Diarization](../../concepts/cards/diarization.md)
- [Speech Recognition](../../concepts/cards/speech-recognition.md)
- [Streaming Audio](../../concepts/cards/streaming-audio.md)
- [Voice Safety](../../concepts/cards/voice-safety.md)

## Related chapters

- [02 Speech And Audio](../../books/13-multimodal-and-frontier-systems/02-speech-and-audio.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
