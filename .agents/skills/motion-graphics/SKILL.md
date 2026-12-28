---
name: motion-graphics
description: Propose a restrained title, callout, zoom or fade to emphasize a point.
---

# motion-graphics

## Trigger
Propose a restrained title, callout, zoom or fade to emphasize a point.

## Inputs and output
Phrase evidence, safe zones, supplied approved graphics or title text, existing layers and framing. ## Contract
Input: a relevant evidence slice with neighboring context, protection flags, applicable preset IDs and optional supplied asset IDs. Output: a JSON array of proposals; return `[]` when uncertain. Each proposal has only `action`, `evidence_id`, `preset` and, where needed, `asset_id`. IDs must exist in the supplied evidence and catalog. Never emit raw times, paths, commands, custom effects or extra fields. These proposals are not approvals.

## Approved presets
Load `templates/motion-graphics.json` and use only these IDs: minimal-title, minimal-callout, subtle-zoom, soft-fade. Pin the resolved version and content digest to the revision. Parameters live in the template, not in the proposal.

## Steps
1. Select one suitable approved treatment and anchor it to supplied phrase evidence.
2. Use only supplied approved graphics or title text; select an existing asset ID when needed.
3. Inspect the first and last frames and avoid competing transforms.

## Example
For a fixture containing these IDs: `[{"action":"callout","evidence_id":"phrase05","preset":"minimal-callout","asset_id":"logo01"}]`

## QC
Check each proposal's asset, if present, exists in the supplied inventory; check the graphic is not clipped, faces and captions remain visible, and transforms do not conflict.
