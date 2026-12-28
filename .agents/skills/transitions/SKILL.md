---
name: transitions
description: Propose transitions between validated retained-shot joins.
---

# transitions

## Trigger
Propose transitions between validated retained-shot joins.

## Inputs and output
Validated join IDs, neighboring retained footage and protected regions. ## Contract
Input: a relevant evidence slice with neighboring context, protection flags, applicable preset IDs and optional supplied asset IDs. Output: a JSON array of proposals; return `[]` when uncertain. Each proposal has only `action`, `evidence_id`, `preset` and, where needed, `asset_id`. IDs must exist in the supplied evidence and catalog. Never emit raw times, paths, commands, custom effects or extra fields. These proposals are not approvals.

## Approved presets
Load `templates/transitions.json` and use only these IDs: clean-cut, fade-to-black. Pin the resolved version and content digest to the revision. Parameters live in the template, not in the proposal.

## Steps
1. Prefer a straight cut at a validated join.
2. Use a fade to black only for a meaningful break when it fits both sides without changing duration.
3. Listen across the join.

## Example
For a fixture containing these IDs: `[{"action":"transition","evidence_id":"join02","preset":"clean-cut"}]`

## QC
Check the join exists, fade bounds fit both retained sides, duration is unchanged and speech is intact.
