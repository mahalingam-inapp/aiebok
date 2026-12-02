# Diarization

## Core explanation

Diarization labels who spoke when in multi-speaker audio—essential for meetings and support calls.

## Example

Support call transcript tags agent versus customer utterances for QA scoring.

## Check your understanding

Diarization error rate on labeled two-speaker test set ≤ target before deploy.

## When to use

Use when the mechanism directly addresses a measured gap versus simpler baselines on your workload.

## Limits

Skip when complexity, latency, or ops burden exceeds demonstrated benefit.

## Common failure modes

- Applying the technique without a baseline comparison
- Ignoring boundary and adversarial inputs
- Optimizing demo cases instead of production slices


## Related concepts

- [Speech Recognition](../../concepts/cards/speech-recognition.md)
- [Streaming Audio](../../concepts/cards/streaming-audio.md)
- [Text To Speech](../../concepts/cards/text-to-speech.md)
- [Voice Safety](../../concepts/cards/voice-safety.md)

## Related chapters

- [02 Speech And Audio](../../books/13-multimodal-and-frontier-systems/02-speech-and-audio.md)

## Related study

- [Question index](../../reference/question-index.md)
- [Guided lessons](../../lessons/index.md)
