# ClipForge — start here

**Design only.** One run edits one recording. No executable editor or measured demo yet.

| Need | Read |
|---|---|
| Safety, scope, acceptance | [Specification](specs/01-talking-head-editor/spec.md) |
| Components, data, review and risks | [Plan](specs/01-talking-head-editor/plan.md) |
| Skill inputs, decisions and checks | [Editing guide](specs/01-talking-head-editor/skills.md) |
| Next implementation step | [Tasks](specs/01-talking-head-editor/tasks.md) |
| New feature | Copy the three [blank templates](specs/_templates/) into a numbered feature folder. |

## One recording, four checks

[Analyze](stages/01_analyze/CONTEXT.md) → [Propose](stages/02_propose/CONTEXT.md) → [Review](stages/03_review/CONTEXT.md) → [Export](stages/04_export/CONTEXT.md).

Stage contracts describe future files, not existing inputs. Paths starting with `./` in contracts refer to one private `workspace/<run-id>/` so recordings never share state. Contracts stay here rather than being copied per video. Each automated stage writes `check.md` beside its output: first line `pass` or `fail: <reason>`, followed by input and output fingerprints. Missing, stale or failed checks stop progress. Human approval is separate. Resume at the earliest invalid stage, never infer approval from an MP4.
