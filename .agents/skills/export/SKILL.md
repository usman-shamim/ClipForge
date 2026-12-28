---
name: export
description: Request a reviewed vertical delivery profile; never authorize rendering.
---

# export

## Trigger
Request a reviewed vertical delivery profile; never authorize rendering.

## Inputs and output
Recording evidence, reviewed framing, pinned output profile and reviewed revision. ## Contract
Input: a relevant evidence slice with neighboring context, protection flags, applicable preset IDs and optional supplied asset IDs. Output: a JSON array of proposals; return `[]` when uncertain. Each proposal has only `action`, `evidence_id`, `preset` and, where needed, `asset_id`. IDs must exist in the supplied evidence and catalog. Never emit raw times, paths, commands, custom effects or extra fields. These proposals are not approvals.

## Approved presets
Load `templates/export.json` and use only these IDs: vertical-1080p. Pin the resolved version and content digest to the revision. Parameters live in the template, not in the proposal.

## Steps
1. Select the pinned profile for the reviewed framing.
2. Request validation of the exact revision and wait for independent terminal confirmation.
3. Route delivery to the renderer only after validation and confirmation; a proposal alone is never permission to render.

## Example
For a fixture containing these IDs: `[{"action":"export","evidence_id":"recording01","preset":"vertical-1080p"}]`

## QC
Verify resolution, audio, duration and playback against the approved map; preserve originals and never overwrite an existing export.
