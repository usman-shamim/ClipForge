---
name: audio-and-color
description: Propose measured audio correction or reviewed neutral color correction.
---

# audio-and-color

## Trigger
Propose measured audio correction or reviewed neutral color correction.

## Inputs and output
Whole-recording evidence, measured loudness, peaks and exposure, plus original audio and visual comparison. ## Contract
Input: a relevant evidence slice with neighboring context, protection flags, applicable preset IDs and optional supplied asset IDs. Output: a JSON array of proposals; return `[]` when uncertain. Each proposal has only `action`, `evidence_id`, `preset` and, where needed, `asset_id`. IDs must exist in the supplied evidence and catalog. Never emit raw times, paths, commands, custom effects or extra fields. These proposals are not approvals.

## Approved presets
Load `templates/audio-and-color.json` and use only these IDs: natural-voice, neutral-color. Pin the resolved version and content digest to the revision. Parameters live in the template, not in the proposal.

## Steps
1. Compare measurements with preset bounds and propose only needed correction.
2. Compare the corrected audio with the original; apply neutral color only after visual review.
3. Keep the original voice character and reject corrections that clip, pump or crush shadows.

## Example
For a fixture containing these IDs: `[{"action":"normalize","evidence_id":"audio01","preset":"natural-voice"}]`

## QC
Check measured peak and loudness, listen for pumping and voice changes, and inspect shadow detail. Unmeasured defects yield `[]`.
