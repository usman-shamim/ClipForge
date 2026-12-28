---
name: b-roll
description: Propose supplied B-roll that illustrates narration without replacing it.
---

# b-roll

## Trigger
Propose supplied B-roll that illustrates narration without replacing it.

## Inputs and output
Topic evidence, neighboring context, protection flags and supplied approved asset inventory with duration and framing. ## Contract
Input: a relevant evidence slice with neighboring context, protection flags, applicable preset IDs and optional supplied asset IDs. Output: a JSON array of proposals; return `[]` when uncertain. Each proposal has only `action`, `evidence_id`, `preset` and, where needed, `asset_id`. IDs must exist in the supplied evidence and catalog. Never emit raw times, paths, commands, custom effects or extra fields. These proposals are not approvals.

## Approved presets
Load `templates/b-roll.json` and use only these IDs: full-frame. Pin the resolved version and content digest to the revision. Parameters live in the template, not in the proposal.

## Steps
1. Match the supplied asset to the spoken meaning.
2. Verify its approved status, usable length and framing; retain existing cutaways.
3. Propose video-only placement anchored to speech, preserving narration. Reject missing or short assets rather than stretching or looping.

## Example
For a fixture containing these IDs: `[{"action":"place","evidence_id":"speech08","preset":"full-frame","asset_id":"asset02"}]`

## QC
Check that each proposal's asset exists in the supplied inventory, fits the interval, does not obscure protected content and leaves narration intact.
