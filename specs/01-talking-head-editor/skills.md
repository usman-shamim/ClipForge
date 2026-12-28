# Editing guide — design for the seven skill files

The coordinator runs only after complete coverage. It selects relevant skills, combines suggestions, flags conflicts and routes to review. No skill approves its own work. Each future SKILL.md includes trigger, inputs, output, ordered procedure, approved preset list, example and QC. The V1 preset catalog and branding defaults in `templates/*.json` are approved; values live only in versioned JSON.

## Shared decision format
Input: one relevant evidence slice plus its neighboring context, protection flags, applicable preset IDs and optional asset IDs. Output: a JSON array of proposals; return [] when uncertain. Each example below is shorthand for action, evidence_id, preset and optional asset_id. For example `[{"action":"place","evidence_id":"speech08","preset":"full-frame","asset_id":"asset02"}]`. Example IDs are fictional and valid only in a fixture containing them. Reject extra fields. No raw times, paths, shell syntax or custom effects.

## speech-cleanup — propose removals
Use for silence, false starts, stutters or repeated takes. Read aligned words, candidate intervals, pauses and protected regions. Compare adjacent phrases → retain the complete intended take → propose only a precomputed safe interval. Example: `remove / cut03 / natural-clean`. Listen before and after; keep breaths, emphasis, uncertain syllables and covered B-roll. Never reconstruct speech.

## captions — make speech readable
Use aligned speech and corrected display text. Group by phrase → select the highlighted word from aligned IDs → apply brand style. Example: `caption / phrase02 / brand-highlight`. Check safe zones, contrast, wrapping, spelling and active-word sync. Fall back to phrase highlighting when word alignment is unreliable; corrections that change alignment need review.

## b-roll — illustrate without replacing narration
Use supplied asset inventory and topic evidence. Match meaning → verify usable length and framing → overlay only video. Example: `place / speech08 / full-frame / asset02`. Preserve narration and existing cutaways. Reject missing, short or unapproved assets rather than stretching or looping them.

## motion-graphics — emphasize one point
Use phrase evidence, safe zones and supplied graphics or approved title text. Choose a title, callout, subtle zoom or fade → anchor to a phrase → inspect first and last frames. Example: `callout / phrase05 / minimal-callout / logo01`. Approved presets: minimal-title, minimal-callout, subtle-zoom, soft-fade. Reject clipping, face obstruction and competing transforms.

## transitions — connect retained shots
Use validated join IDs. Prefer a straight cut → add a brief fade only for a meaningful break → listen across the join. Example: `transition / join02 / clean-cut`. Optional fade-to-black must fit both sides without changing duration. No decorative transitions by default.

## audio-and-color — correct measured defects
Use whole-recording evidence, loudness, peak and exposure measurements. Compare to preset bounds → apply only needed correction → compare with original. Example: `normalize / audio01 / natural-voice`. Optional neutral-color only after visual review. Reject clipping, pumping, crushed shadows or altered voice character.

## export — request delivery, not authorization
Use recording evidence, reviewed framing and pinned output profile. Select profile → request validation → wait for independent terminal confirmation. Example: `export / recording01 / vertical-1080p`. Verify resolution, audio, duration and playback against the approved map. An export proposal is never permission to render.
