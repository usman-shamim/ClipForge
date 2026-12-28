---
name: speech-cleanup
description: Propose conservative speech cleanup for silence, false starts, stutters and repeated takes.
---

# speech-cleanup

## Trigger
Propose conservative speech cleanup for silence, false starts, stutters and repeated takes.

## Inputs and output
Aligned words, precomputed safe cut intervals, pauses, neighboring phrases and protected regions. ## Contract
Input: a relevant evidence slice with neighboring context, protection flags, applicable preset IDs and optional supplied asset IDs. Output: a JSON array of proposals; return `[]` when uncertain. Each proposal has only `action`, `evidence_id`, `preset` and, where needed, `asset_id`. IDs must exist in the supplied evidence and catalog. Never emit raw times, paths, commands, custom effects or extra fields. These proposals are not approvals.

## Approved presets
Load `templates/speech-cleanup.json` and use only these IDs: natural-clean. Pin the resolved version and content digest to the revision. Parameters live in the template, not in the proposal.

## Steps
1. Compare adjacent phrases and keep the complete intended take.
2. Propose only a precomputed safe interval with `remove`; retain ambiguous syllables, natural breaths, emphasis, intentional repetition and protected cutaways. Never reconstruct speech.
3. Listen to both sides of each join before sending it to review.

## Example
For a fixture containing these IDs: `[{"action":"remove","evidence_id":"cut03","preset":"natural-clean"}]`

## QC
Check context and protection flags; an ambiguous repeated word yields `[]`.
