---
name: captions
description: Propose English captions from aligned speech and corrected display text.
---

# captions

## Trigger
Propose English captions from aligned speech and corrected display text.

## Inputs and output
Aligned speech, phrase and word IDs, corrected display text, alignment confidence and safe zones. ## Contract
Input: a relevant evidence slice with neighboring context, protection flags, applicable preset IDs and optional supplied asset IDs. Output: a JSON array of proposals; return `[]` when uncertain. Each proposal has only `action`, `evidence_id`, `preset` and, where needed, `asset_id`. IDs must exist in the supplied evidence and catalog. Never emit raw times, paths, commands, custom effects or extra fields. These proposals are not approvals.

## Approved presets
Load `templates/captions.json` and use only these IDs: white-outline (default), clean-white. Pin the resolved version and content digest to the revision. Parameters live in the template, not in the proposal.

## Steps
1. Group English display text by phrase and anchor each caption to its supplied phrase evidence.
2. Select the approved white style; use outlined white by default. Keep all words white, with no colored highlights.
3. If word alignment is unreliable, use phrase-level timing; corrections that change alignment require review.

## Example
For a fixture containing these IDs: `[{"action":"caption","evidence_id":"phrase02","preset":"white-outline"}]`

## QC
Check spelling, contrast, safe zones, wrapping and sync. Missing or uncertain anchors yield `[]`.
