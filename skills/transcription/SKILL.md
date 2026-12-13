---
name: transcription
description: Use when transcribing audio or video to text: meetings, interviews, lectures, or voice notes.
---

# Transcription

## When to use
- Audio or video needs a written transcript.
- A transcript needs cleaning up or summarising.

## Workflow
1. Work in bounded chunks (a few minutes each) so a failure loses minutes, not hours.
2. Transcribe with a speech-to-text model, then check names, numbers, and technical terms by ear — models get those wrong.
3. Keep the transcript faithful: mark unclear parts as [unclear], do not invent words to fill gaps.
4. Add speaker labels and timestamps at sensible breaks, not every sentence.
5. If a summary is wanted, summarise from the checked transcript, not from memory.
6. Deliver the transcript as text/Markdown plus the summary, and note the audio length and language.

## Deliverable
- A transcript (with speakers and timestamps) and, if asked, a summary.
- A note on unclear sections and the language/dialect.

## Pitfalls
- Publishing an unchecked auto-transcript — names and numbers will be wrong.
- Inventing words for unclear audio instead of marking it.
- Transcribing a whole 2-hour file in one go and losing it on a crash.

## Tools
- whisper / faster-whisper for transcription, ffmpeg to split audio.
