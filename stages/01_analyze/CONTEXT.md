# 01 Analyze — establish full coverage

## Inputs
Working: `./input/manifest.json` references read-only local originals and supplied assets. Reference: [R1–3, R9–10](../../specs/01-talking-head-editor/spec.md).

## Process
Probe and fingerprint first. Stream audio locally, transcribe, measure pauses and inspect footage for changes. Mark uncertain B-roll for manual protection. Record coverage independently of transcript word spans. Do not propose edits here.

## Outputs
`./01_analyze/output/evidence.json`, `./01_analyze/output/transcript.json`, `./01_analyze/output/coverage.json`.

## Check
Require complete decoded coverage, stable source identity and valid timestamped IDs. Write `./01_analyze/output/check.md`. Stop on gaps or missing audio.
