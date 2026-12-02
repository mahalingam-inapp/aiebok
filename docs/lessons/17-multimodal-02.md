# Speech and Audio

**Lesson ID:** `17-multimodal-02`

## Objective

Connect ASR, diarization, audio understanding, TTS, streaming, latency, consent, and voice safety.

## Read

- Primary: [Speech and Audio](../books/13-multimodal-and-frontier-systems/02-speech-and-audio.md)

## Core concepts

- [speech recognition](../concepts/cards/speech-recognition.md)
- [diarization](../concepts/cards/diarization.md)
- [text-to-speech](../concepts/cards/text-to-speech.md)

## Exercise

Transcribe or use a supplied short reference and mark a low-confidence span. Report word errors separately from speaker attribution errors.

## Practice

- [Run the matching lab](../labs/1302-speech-and-audio.md).

## Check yourself

1. Which span in the example goes to review, one at 0.95 or one at 0.55?
2. What should be shown if a speaker's identity is unclear?
3. What should a streaming evaluation record beyond word errors?

??? question "Answer guidance"
    1. The lower-confidence span at 0.55.
    2. Show the timestamped words and mark the speaker unknown.
    3. Record time to partial and final transcripts and track attribution errors separately.
