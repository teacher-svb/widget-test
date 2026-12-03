---
id: "cwt-player-load-md-2026-12-03"
status: "done"
priority: "high"
assignee: "claude"
epic: "code-walkthrough"
dueDate: null
created: "2026-12-03T11:01:37.000Z"
modified: "2026-12-03T11:16:59.000Z"
completedAt: "2026-12-03T11:16:59.000Z"
labels: ["v0.2.0", "m1", "player", "core"]
order: "ad"
---
# CWT: Speler leest lesson.md

`player/player.js`: YAML-subset-parser + `parseLesson(text)` (publiek als `CodePlayer.parseLesson`), `loadLesson(url)` haalt één .md op; audio relatief aan de .md-URL (`new URL`). `mount(el, url)`; een URL op `/` krijgt `lesson.md`. Bronregel in de explainer toont `<url>#<stap-id>`.

Acceptatie:
- AC1: equivalentietest: oude loader (git HEAD) op oude mappen vs nieuwe loader op lesson.md geeft identieke stappen, codes, cues, explainers, typvensters en duurtijden voor alle 5 lessen.
- AC2: pariteitstest JS-parser vs `tools/lessonmd.py` op alle lessen.

## Result
- `player/player.js`: YAML subset parser and `parseLesson(text, where)` (ported from tools/lessonmd.py, same error messages), public as `CodePlayer.parseLesson`; `loadLesson(src)` fetches one lesson.md (a URL ending in `/` gets `lesson.md`) and resolves audio relative to the lesson.md URL. `mount(root, src, options)`. Parse errors (`LessonError`) are shown without the "serve the folder over HTTP" hint. Source line under the explainer shows `<url>#<step-id>` ("Source: "). The rest of the playback code did not change.
- AC1 (one-off script in the scratchpad): old loader from git HEAD on the old folders vs new loader on lesson.md, with stubbed fetch/Audio. Identical for all 5 lessons (71 steps, 98 audio tracks): code, codeMissing, view, chapter, typing cost, morph, cues, rendered explainer, audio, found, duration, typeStart/typeEnd, total.
- AC2: `node tools/test-player-parser.js` → 33/33 agree (5 lessons + 15 YAML samples incl. 8 refused + 13 lesson samples incl. 11 refused, with identical error messages). Found one difference while doing this (formatting of the languages list in an error message); fixed in Python.
- Not verified: real browser playback (audio, CodeMirror, UI). That is on the review card.
