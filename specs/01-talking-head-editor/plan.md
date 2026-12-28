# Plan: ClipForge V1

- Spec: [01 Talking-head editor](spec.md)

## 1. Approach
One Pi session routes seven skills; no resident worker per effect. Python owns source times and validation. FFmpeg and whisper.cpp run sequentially. Keep private run data outside version control and outside the remote agent’s readable context. See the [stage contracts](../../CONTEXT.md).

Development split after approval: integration owner coordinates evidence, review and export work. A second mate can review skill consistency once provisioned; no second mate or workers are required at playback time.

## 2. Files
The skills, preset templates and synthetic preset tests exist; the editor and other components below remain planned.

| File | New or changed | What it does |
|---|---|---|
| AGENTS.md | New, owner-maintained | Short routing entry to stage contracts and R1–R10; no duplicate policy |
| .agents/skills/talking-head-edit/SKILL.md | New | Select relevant [specialist skills](skills.md), never bypass checks |
| .agents/skills/<skill>/SKILL.md | New ×7 | Creative decisions only |
| templates/personal-branding.json and templates/<skill>.json | New | Font, palette, safe zones; versioned preset registry and allowed ranges |
| schemas/evidence.schema.json and schemas/timeline.schema.json | New | Closed data structures, version and action-specific fields |
| scripts/analyze.py and scripts/transcribe.py | New | Probe, stream local audio, identify evidence and coverage |
| scripts/validate.py and scripts/retime.py | New | Validate references, compile retained intervals and mapped overlays |
| scripts/review.py and review/ | New | Loopback-only review, revision storage and terminal confirmation |
| scripts/render.py | New | Fixed FFmpeg operations, output checks and report |
| tests/ | New | Synthetic fixtures and separate real recording trial |

Keep requested `scripts/` and `templates/` names rather than adding duplicate ICM directories. JSON is the machine-readable exception to Markdown. Stage folders describe the process; private outputs belong to a run.

## 3. Data
Illustrative only, not detected evidence. One editable timeline for V1 and V2. Local code supplies metadata, IDs and status; the model supplies only permitted proposal fields.

```json
{
  "schema_version": "1.0",
  "revision": 1,
  "source_id": "src01",
  "evidence_digest": "example-only",
  "preset_digest": "example-only",
  "decisions": [
    {"id":"d1","action":"remove","evidence_id":"cut03","preset":"natural-clean","status":"pending"}
  ]
}
```

Source manifest maps IDs to local paths, SHA-256, stream properties, duration and rotation. Evidence records contain ID, kind, source ID, integer start/end milliseconds, confidence, protection flags and parent IDs; keep exact source time base for frame/sample conversion. Store corrected display text separately from the original transcript. Pin resolved preset versions and asset fingerprints per run. Unknown versions stop; V2 reads V1 through tested migrations on copies. Kdenlive is an interchange view, never a second authority.

## 4. Functions
| Function | Input | Output | Rules |
|---|---|---|---|
| analyze | Manifest + recording | Transcript, coverage, evidence | R1–3 |
| propose | Permitted evidence, preset catalog | Pending decisions | R2, R9 |
| validate | Timeline, manifest, registry | Errors by decision ID | R2, R5–6 |
| retime | Accepted cuts, overlays | Derived playback map | R7 |
| render | Confirmed revision and map | New MP4 and report | R8–10 |

Use half-open intervals [start,end). For surviving time t subtract the duration of all removed portions before t. Intersect overlays with retained spans first; split at cuts and flag truncated words or lost anchors for review. Reject intersecting removals, not adjacent ones. Allow compatible layers such as audio plus captions; reject competing transforms or obscured captions. V1 fades do not shorten the timeline. Preview and export consume the same derived map.

## 5. Screens
Local browser: 360p proxy, source/edited toggle, evidence list, context playback, transcript search, caption editor, graphics and protected-region markers. Terminal: revision, accepted/rejected/pending counts, warnings, output path and explicit confirmation. Bind only to loopback, restrict origin and run assets, use a per-run token, no external resources. Stale edits must reload rather than overwrite.

## 6. Test plan
| Test name | Checks criterion | Test file |
|---|---|---|
| Coverage, pauses and protection | R1, R3 | tests/test_analysis.py |
| Unknown IDs, versions, ranges, assets and overlap | R2, R6 | tests/test_validation.py |
| Preview, corrections and stale confirmation | R4, R5 | tests/test_review.py + manual browser check |
| Adjacent cuts, split overlays and deleted anchors | R7 | tests/test_retime.py |
| Output collisions, interruption and measurements | R8, R10 | tests/test_export.py + real trial |
| Denied, scoped and expired consent | R9 | tests/test_privacy.py |

## 7. Risks
- Inspection snapshot: i5-3320M, 7.6 GiB RAM, 2.4 GiB available and 46 GiB free at inspection. Recheck before work. Pi, Python, Chromium and FFmpeg with libx264, subtitles, drawtext and silencedetect detected. whisper.cpp CLI not on PATH; model weights, fonts, model access and costs unverified.
- Start with quantized multilingual tiny/base, limited threads and sequential processing. Benchmark before choosing defaults. No GPU assumption. Use a disk-backed proxy and stream audio; never load a full recording in memory.
- A remote Pi session can disclose local tool output. Local preprocessing must operate independently; send only explicitly previewed payloads to a restricted model session without file or shell access. If isolation is unavailable, disable remote proposals.
- Silence is not editorial intent. Listen across joins; avoid auto-crop of faces, subtitles or existing graphics. Default to fit with padding unless framing is reviewed.
