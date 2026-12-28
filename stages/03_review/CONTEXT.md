# 03 Review — approve the exact edit

## Inputs
Working: `./02_propose/output/check.md`, `./02_propose/output/timeline.json`, `./01_analyze/output/transcript.json`, `./input/manifest.json`. Reference: [screens and timing](../../specs/01-talking-head-editor/plan.md).

## Process
Require fresh pass. Compare original and edited playback, inspect joins and overlays, correct captions and resolve each decision. Recompute timing on every change. Present the final revision in the terminal.

## Outputs
Update the same timeline. Record explicit confirmation in `./03_review/output/approval.json` bound to timeline, sources, assets, preset digests and playback map.

## Check
Human: no pending items, unresolved warnings or missing anchors. No confirmation means no export. Any relevant change voids approval.
