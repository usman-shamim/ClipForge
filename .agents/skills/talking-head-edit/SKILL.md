---
name: talking-head-edit
description: Coordinate a complete, reviewed talking-head edit using the seven V1 specialist skills.
---

# talking-head-edit

## Trigger
Use for a local talking-head recording needing cleanup, captions, overlays, correction or vertical delivery.

## Inputs and output
Input: complete recording analysis and coverage, evidence with neighboring context and protection flags, supplied approved assets, versioned preset catalog and scoped disclosure consent. Output: a JSON array of pending specialist proposals containing only `action`, `evidence_id`, `preset` and optional `asset_id`; return `[]` when uncertain. No raw times, paths, commands, custom effects or extra fields. Local code owns timing and validation.

## Approved presets
Use only IDs from `templates/<skill>.json` and `templates/personal-branding.json`; pin resolved versions and content digests to the reviewed revision. Default captions are `white-outline`; `clean-white` is the other English V1 style. Preset parameters are not creative instructions or executable code.

## Steps
1. Require complete analysis of the entire recording before proposing anything. If coverage is incomplete, return `[]`.
2. Keep media local. Before any remote disclosure, obtain informed permission for the exact payload; without it, use local review only. Use only supplied assets.
3. Route relevant evidence slices to `speech-cleanup`, `captions`, `b-roll`, `motion-graphics`, `transitions`, `audio-and-color` and `export` as applicable. Each specialist returns proposals, never approvals.
4. Combine proposals, flag conflicts and route them to independent validation and local review. Preserve uncertain speech, breathing, intentional repetition and protected cutaways; never replace the voice.
5. Require individual decisions and caption correction, revalidate source/asset fingerprints, preset versions, bounds, overlaps and mapped anchors, then obtain terminal confirmation of the exact reviewed revision before export. Any later change invalidates confirmation.

## Example
In a fixture with `cut03` and `phrase02`, a pending result could be `[{"action":"remove","evidence_id":"cut03","preset":"natural-clean"},{"action":"caption","evidence_id":"phrase02","preset":"white-outline"}]`. Missing evidence or uncertain cleanup yields no corresponding proposal.

## QC
Check full coverage, valid IDs and presets, consent, protection flags and conflicting layers. Review cut context, transcript, captions and graphics locally. Confirm retimed overlays have surviving anchors; never silently relocate one. Export is a separate, independently confirmed operation that preserves source and existing outputs.
