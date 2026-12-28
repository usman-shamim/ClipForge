# 02 Propose — select supported edits

## Inputs
Working: `./01_analyze/output/check.md`, `./01_analyze/output/evidence.json`, `./01_analyze/output/transcript.json`. Reference: [skill guide](../../specs/01-talking-head-editor/skills.md).

## Process
Require fresh pass. Select only relevant context in bounded slices after full analysis. Preview the exact outbound payload and obtain permission before remote use. Otherwise allow manual local choices only. Resolve all IDs locally; combine nonconflicting proposals as pending.

## Outputs
`./02_propose/output/timeline.json` is the run’s sole editable timeline. Review updates it in place with revision checks; proposal validation covers the immutable candidate set, not mutable approvals.

## Check
Reject unknown evidence, unapproved presets, unsafe fields and incompatible layers. Write `./02_propose/output/check.md`. A changed candidate set requires revalidation.
