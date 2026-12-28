# 04 Export — produce and verify a new video

## Inputs
Working: `./03_review/output/approval.json`, `./02_propose/output/timeline.json`, `./01_analyze/output/evidence.json`, `./input/manifest.json`. Reference: [delivery criteria](../../specs/01-talking-head-editor/spec.md).

## Process
Recheck all fingerprints, approvals, bounds, disk space and derived timing. Encode locally to a unique temporary file with overwrite disabled. Probe and decode before publishing without replacement. Leave prior outputs intact on failure.

## Outputs
`./04_export/output/<unique-id>.mp4` and `./04_export/output/report.md`. Record elapsed render seconds, peak memory measurement method, tool versions, input/output duration, test results and unverified features.

## Check
Write `./04_export/output/check.md`. Verify 1080×1920 H.264/AAC, expected duration within one frame plus codec padding, audio sync, unchanged originals and successful playback. For the 30-second trial inspect one approved cut, one corrected caption and one supplied graphic by eye and ear. Record manual checks separately.
