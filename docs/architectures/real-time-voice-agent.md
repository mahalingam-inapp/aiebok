# Real-Time Voice Agent

## Goal

Streaming ASR/TTS with safety and latency SLOs.

## Follow one request

Receive streaming audio → emit partial transcripts → verify final words and speaker → route or reply.

## Replay a failure

A low-confidence segment contains a date needed for the next action.

## Evidence to review

The system confirms the date with the user or hands off. Track recognition errors and latency separately.
