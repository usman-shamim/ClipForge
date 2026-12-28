# Spec: 01 Talking-head editor

- Feature: 01 Talking-head editor
- Status: Draft — implementation not approved

## 1. Goal
Turn one local talking-head recording into a vertical video without losing the speaker’s meaning, original voice or control over private material. Reuse the same visual style across recordings.

## 2. User stories
- As an editor, I want to hear both sides of a cut before deciding.
- As a creator, I want to correct words and reuse branding without changing the source.
- As the owner, I want to know exactly what leaves my machine and what was rendered.

## 3. Rules
- R1: Analyze the entire recording before suggesting edits. Incomplete coverage stops proposals.
- R2: Tie each decision to existing timed evidence and an approved, versioned preset. No model-supplied times, arbitrary effects or commands.
- R3: Keep speech, breathing room, intentional repetition and existing cutaways by default. Never synthesize or replace the voice. Ambiguous material stays.
- R4: Show cut context, transcript, captions and graphics locally before export.
- R5: Support individual approval, rejection and caption corrections. Require final terminal confirmation of the exact reviewed revision.
- R6: Reject changed sources/assets, invalid parameters, out-of-bounds intervals and incompatible overlaps before export.
- R7: Map every retained caption and overlay to edited time. Never silently relocate content whose anchor was removed.
- R8: Create a distinct 1080×1920 video. Never alter originals or replace an existing export.
- R9: Keep media and rendering local. Require informed permission before any remote disclosure, including text excerpts or frames. No consent means local review only.
- R10: Fit an 8 GB laptop without heavy services, paid add-ons or concurrent heavy jobs.

## 4. Acceptance criteria
- R1-a: Given 30 s of video, when analysis stops at 29 s, then zero edits are proposed.
- R2-a: Given 12 evidence items, when a decision references a missing 13th item, unknown preset or explicit start time, then reject it.
- R3-a: Given a deliberate repeated word, a natural pause and a protected cutaway, when cleanup runs, then all three remain unless individually reviewed and explicitly authorized.
- R4-a: Given one proposed cut and graphic, when preview opens, then both are visible alongside the transcript and playable context.
- R5-a: Given two cuts, when one is rejected and a caption corrected, then only the accepted cut and corrected text appear; later changes invalidate confirmation.
- R6-a: Given a 30 s source, when an edit ends at 31 s, cuts intersect, a fingerprint differs or a zoom exceeds its limit, then no render starts.
- R7-a: Given removal of [3,5) s, when a caption and graphic begin at 8 s, then both begin at 6 s. A fully removed anchor requires review.
- R8-a: Given an occupied destination, when exporting, then a new playable 1080×1920 MP4 is created and both previous files remain byte-identical.
- R9-a: Given no permission, when analysis completes, then zero recording-derived bytes reach a remote model.
- R10-a: Given the target laptop, when running the 30 s trial, then at most one heavy operation runs and elapsed time and peak memory are reported.

## 5. Edge cases
No audio, corrupt media, uncertain speech boundaries, overlapping speakers, variable frame rate, rotation, missing fonts/assets, exhausted disk and interrupted exports must produce actionable warnings or stop safely. Never treat missing transcription as silence.

## 6. Not included
V1 excludes advanced motion, additional style packs and Kdenlive interchange (V2), voice generation, automatic asset downloads and unattended publishing.

## 7. Questions and client answers
| Question | Client's answer |
|---|---|
| Which recording, graphic and brand defaults? | Recording and graphic pending; use supplied media only. V1 preset catalog and branding defaults in `templates/*.json` are approved. |
| Remote disclosure? | Ask separately for the exact payload; no standing permission. |
| Final approval? | Terminal; browser review retained. |

## 8. Change log
- v1 draft: consolidated original editor requirements, seven reusable skills and staged review. No implementation or benchmark claimed.
