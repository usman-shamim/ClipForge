# Tasks: ClipForge V1

- Plan: [Implementation plan](plan.md)
- Start only after approval. Each item targets 15–30 minutes; split larger items before starting. Write a failing check first, then implement and verify. Check boxes only after evidence exists.

## Development crew routing
Use Codex models only for delegated work. Verify current availability, account capacity and pricing before selection. Prefer the least expensive capable model, not the largest by default. Use low effort for mechanical changes, medium for bounded integration, high for ambiguous correctness or privacy issues. Escalate only for demonstrated need; record the reason. If no suitable Codex model is available, stop and ask. Keep media and transcripts out of developer sessions. Use synthetic fixtures.

## Foundation — second mate coordinates consistency if available
- [ ] 1 (R2–3): Document coordinator and cleanup rules | Files: talking-head-edit and speech-cleanup skills | Done when: ambiguous repetition example is retained.
- [ ] 2 (R2–4): Document captions and B-roll | Files: corresponding skills and templates | Done when: examples resolve against fixture assets.
- [ ] 3 (R2–4): Define graphics and transitions | Files: corresponding skills and templates | Done when: unsupported effects fail.
- [ ] 4 (R6–8): Define audio, color and export | Files: corresponding skills and templates | Done when: bounds and profile checks pass.
- [ ] 5 (R2): Pin brand and presets | Files: templates/ | Done when: style edits cannot silently change prior revisions.

## Evidence crew
- [ ] 6 (R1, R8): Probe and fingerprint media | Files: scripts/analyze.py | Done when: changed media invalidates cached analysis.
- [ ] 7 (R1, R10): Stream local transcription | Files: scripts/transcribe.py | Done when: missing model or incomplete audio stops proposals.
- [ ] 8 (R1–3): Generate timed evidence | Files: schemas/evidence.schema.json, scripts/analyze.py | Done when: coverage gaps and protected intervals are detected.
- [ ] 9 (R3): Classify candidate retakes | Files: scripts/analyze.py | Done when: uncertain cases stay untouched.
- [ ] 10 (R9): Restrict model payload | Files: proposal boundary and privacy tests | Done when: denied or changed payload sends nothing.

## Timeline crew
- [ ] 11 (R2): Define closed decision variants | Files: schemas/timeline.schema.json | Done when: invented fields fail.
- [ ] 12 (R6): Validate references and layers | Files: scripts/validate.py | Done when: wrong assets, versions and overlaps fail.
- [ ] 13 (R7): Compile retained intervals | Files: scripts/retime.py | Done when: boundary tests pass.
- [ ] 14 (R7): Map captions and graphics | Files: scripts/retime.py | Done when: lost anchors require review.

## Review and delivery crew
- [ ] 15 (R4): Serve restricted local proxy | Files: scripts/review.py, review/ | Done when: arbitrary files and foreign origins are denied.
- [ ] 16 (R4–5): Add playback and corrections | Files: review/ | Done when: edited preview matches the playback map.
- [ ] 17 (R5): Bind terminal approval | Files: scripts/review.py | Done when: stale approval cannot render.
- [ ] 18 (R8): Encode retained video and audio | Files: scripts/render.py | Done when: existing paths are preserved.
- [ ] 19 (R7–8): Composite caption and graphic | Files: scripts/render.py | Done when: both match preview after a cut.
- [ ] 20 (R8–10): Run automated tests and real trial | Files: tests/, private run report | Done when: report includes observed performance and limitations. Mark Done only after acceptance.
