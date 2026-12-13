---
name: dubbing-subtitles
description: Use when dubbing audio into another language, or adding subtitles/captions (SRT/VTT) to a video.
---

# Dubbing & Subtitles

## When to use
- A video needs subtitles, captions, or a dubbed voice track.
- Existing subtitles are wrong, out of sync, or unreadable.

## Workflow
1. Transcribe the source audio first (or get the script) and verify names, numbers, and quotes.
2. Translate meaning and tone, not word-for-word; keep lines short (max ~42 characters, 1–2 lines, 1–6 seconds on screen).
3. Time each subtitle to the speech: start on the first word, end just after the last; never let a line span a scene cut.
4. For dubbing: match the original's pace and emotion, keep sentences speakable, and check the dubbed audio against the picture.
5. For TTS dubbing, split long text into short chunks, use a consistent voice, and listen to the full result before delivery.
6. Deliver SRT/VTT with correct timing plus the dubbed audio file, and note the language and any untranslatable terms.

## Deliverable
- Subtitle file (SRT/VTT) timed to the video, and/or dubbed audio/video.
- A note of language, timing offset if any, and lines that were paraphrased.

## Pitfalls
- Auto-translated subtitles published without a human check.
- Lines too long or too fast to read; subtitles covering faces or key visuals.
- Dubbing that ignores the original emotion and sounds flat.

## Tools
- ffmpeg (burn in / mux), whisper (transcribe), SRT editors, TTS APIs.
