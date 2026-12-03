---
id: "cwt-narrate-md-2026-12-03"
status: "done"
priority: "medium"
assignee: "claude"
epic: "code-walkthrough"
dueDate: null
created: "2026-12-03T11:01:37.000Z"
modified: "2026-12-03T11:21:04.000Z"
completedAt: "2026-12-03T11:21:04.000Z"
labels: ["v0.2.0", "m1", "tools", "narration"]
order: "af"
---
# CWT: narrate.py op lesson.md

Cues uit de subtitles-fences, audio naar het pad uit `audio`-patroon/stap-override, echte timings terug in de fence. Zonder audiopatroon zet het script `audio:` in de frontmatter. `--steps`, `--lang`, `--profile`, `--dry-run`, studio-engine blijven werken.

Acceptatie:
- AC1: `--dry-run` geeft per les hetzelfde plan als vóór de migratie.
- AC2: test met een `command`-engine (ffmpeg-sinus) op een kopie: mp3 geschreven, fence bijgewerkt, rest van het bestand byte-gelijk.

## Result
- `tools/narrate.py` takes a lesson folder or its lesson.md. It reads cues from the `vtt subtitles` block of each step/language, writes audio to the lesson's `audio` pattern (or a step's `audio`), writes the real timings into that block with `Lesson.set_subtitles`, and adds `audio: audio/{step}[.{lang}].mp3` to the front matter when the lesson had none. The studio engine works the same; studio job keys stay `<lesson folder>/<step>[/<lang>]`, so existing studio outputs are reused.
- AC1: `--dry-run` with a temporary `command` profile (all real profiles use the studio, which a dry run would contact): output byte-identical to the old narrate.py on the old lessons, for all 5 lessons (26/14/216/132/9 lines). `--lang en --steps …` also works.
- AC2, on scratch copies, with ffmpeg sine "TTS": single-language lesson without audio pattern → `audio/02-loop.mp3` (3.4 s) written; diff of lesson.md = one added front matter line + the 3 timing lines of that step. Multilingual lesson, `--lang en`: only the timings of the English block of 03-export changed; nl audio byte-identical.
- Studio engine against a fake studio server (engines/jobs/files endpoints): audio written, timings from the studio in the block, job key `a/01-array`.
- Not verified: a real TTS engine and the real Narration Studio.
