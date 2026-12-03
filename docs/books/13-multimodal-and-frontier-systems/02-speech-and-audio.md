# 13.2 — Speech and Audio

<p class="study-position" data-course="13-multimodal-and-frontier-systems" data-lecture="02-speech-and-audio.md">Documents, vision, and audio · Lecture 2 of 6</p>

[← Vision and Document Intelligence](01-vision-and-document-intelligence.md) · [Course outline](index.md#course-outline){ .study-overview } · [Image and Video Generation →](03-image-and-video-generation.md)
{: .study-directions }

??? note "Jump to a lecture"

    **Documents, vision, and audio**

    - [Vision and Document Intelligence](01-vision-and-document-intelligence.md)
    - **Speech and Audio** (current)

    **Generative media and bounded action**

    - [Image and Video Generation](03-image-and-video-generation.md)
    - [Computer Use and Embodied Action](04-computer-use-and-embodied-action.md)

    **Emerging systems and evidence**

    - [Long Context, World Models, and Continual Learning](05-long-context-world-models-and-continual-learning.md)
    - [How to Track the Frontier](06-how-to-track-the-frontier.md)

*Read 25 min · Worked example 20 min · Code/design practice 45–60 min · Review 10 min*

[Download the course notebook](../../assets/notebooks/13-multimodal-and-frontier-systems.ipynb){ download } · Use the exercise under **Lecture 02**.

## Before you begin

- Courses 03–12 as relevant, or equivalent experience
- Evidence-oriented research reading
- Risk awareness

## Why this chapter exists

Connect ASR, diarization, audio understanding, TTS, streaming, latency, consent, and voice safety.

## A transcript can hide where the audio failed

The system transcribes the chair well but breaks down on remote participants who have noisy connections. A smooth transcript misattributes one decision.

Slice by speaker and recording condition, and check whether meaning survived rather than only counting word errors. Keep a link to the source time range for a reviewer.

!!! note "Enduring principle"
    Audio systems are temporal, identity-sensitive, and latency-constrained.

## Follow the mechanism

<ol class="lecture-flow" aria-label="Steps of the mechanism"><li>Audio segment</li><li>Transcribe and align</li><li>Inspect quality by speaker or condition</li></ol>

## Core concepts

### Speech Recognition

Speech recognition (ASR) transcribes audio to text with word error rate varying by accent, noise, and domain. See the [Speech Recognition concept card](../../concepts/cards/speech-recognition.md).

**Example:** Call center ASR feeds ticket summary pipeline with custom vocabulary for product names.

**Evidence of understanding:** Report WER on held-out audio including noisy and accented slices.

### Diarization

Diarization labels who spoke when in multi-speaker audio—essential for meetings and support calls. See the [Diarization concept card](../../concepts/cards/diarization.md).

**Example:** Support call transcript tags agent versus customer utterances for QA scoring.

**Evidence of understanding:** Diarization error rate on labeled two-speaker test set ≤ target before deploy.

### Text-To-Speech

Text-to-speech synthesizes natural audio from text with voice, prosody, and latency trade-offs. See the [Text-To-Speech concept card](../../concepts/cards/text-to-speech.md).

**Example:** IVR reads dynamic account balance with consistent brand voice under 500ms first byte.

**Evidence of understanding:** MOS evaluation and latency p95 on 50 test phrases monthly.

### Streaming Audio

Streaming audio processes speech incrementally for real-time captions and voice agents. See the [Streaming Audio concept card](../../concepts/cards/streaming-audio.md).

**Example:** Live meeting captions display partial hypotheses updated as speaker continues.

**Evidence of understanding:** Measure caption delay from speech to stable text on streaming benchmark.

### Voice Safety

Voice safety covers consent, voice cloning abuse, deepfake detection, and secure storage of biometric voice data. See the [Voice Safety concept card](../../concepts/cards/voice-safety.md).

**Example:** Require explicit opt-in before cloning executive voice for IVR.

**Evidence of understanding:** Red-team voice clone misuse scenarios; verify detection or block triggers.

## Worked example

**Situation:** Onboarding includes live HR briefing recordings; system must transcript, diarize speakers, and flag low-confidence spans for review.

**Baseline:** Batch ASR with no timestamps—cannot align to policy mentions.

**Application:** Streaming ASR simulation with chunk timestamps, speaker diarization labels, confidence-based review queue, consent logging for voice data retention.

**Test cases:** (1) Normal: clean single speaker. (2) Boundary: overlapping crosstalk. (3) Adversarial: synthetic voice command injection in recording.

**Measurement:** WER, diarization error rate, p95 streaming latency, flagged-span review rate.

**Design question:** What latency budget forces streaming vs batch ASR architecture?

## Worked walkthrough

### Review the words, the speaker, and the time range

The fixture's first speech span has confidence 0.95, and the second 0.55. The lower-confidence span goes to review. A user interface can show the words alongside start and end times and play the corresponding audio. The speaker should remain unknown when attribution is not established.

Word error rate compares a transcript with a reference. If a 10-word reference has one substitution and one deletion, the error rate is 2/10. A wrong speaker label can be important even if every word is correct. Record that error separately, especially where an attributed commitment changes the next action.

Streaming implementations may show partial text before a final result replaces it. Measure time to first useful text, time to final words, and how often partial text changes. Delay any consequence that depends on an uncertain date or name until it has been confirmed.

## Follow the code

Run the Python example and compare its output with your prediction.

```python
segments = [
    {"start": 0.0, "end": 2.5, "speaker": "HR", "text": "welcome", "conf": 0.95},
    {"start": 2.5, "end": 4.0, "speaker": "?", "text": "mumbled", "conf": 0.55},
]
for s in segments:
    flag = s["conf"] < 0.75
    print(s, "review:", flag)
```

## Engineering practice

Transcribe or use a supplied short reference and mark a low-confidence span. Report word errors separately from speaker attribution errors.

Use the cases in the worked example to check your result. If you write code, add the new case beside the supplied assertions and keep the original case passing. The [course notebook](../../assets/notebooks/13-multimodal-and-frontier-systems.ipynb){ download } includes the demonstration and workshop. See [notebook setup](../../labs/notebooks/index.md) if you are new to Jupyter.

[Open lab 13.2](../../labs/1302-speech-and-audio.md) for the local commands and test scaffold.

## Knowledge check

1. Which span in the example goes to review, one at 0.95 or one at 0.55?
2. What should be shown if a speaker's identity is unclear?
3. What should a streaming evaluation record beyond word errors?

??? question "Answer guidance"
    1. The lower-confidence span at 0.55.
    2. Show the timestamped words and mark the speaker unknown.
    3. Record time to partial and final transcripts and track attribution errors separately.

## Failure clinic

**Diagnosis exercise:** What should be shown if a speaker's identity is unclear?

??? question "Diagnosis guidance"
    Show the timestamped words and mark the speaker unknown.

## Evidence and further study

- Primary papers for the selected modality or frontier claim
- Model and dataset cards for every reproduced system

## Continue

[← Vision and Document Intelligence](01-vision-and-document-intelligence.md) · [Course outline](index.md#course-outline){ .study-overview } · [Image and Video Generation →](03-image-and-video-generation.md)
{: .study-directions .study-directions--footer }
