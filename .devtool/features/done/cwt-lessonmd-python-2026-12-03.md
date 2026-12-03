---
id: "cwt-lessonmd-python-2026-12-03"
status: "done"
priority: "high"
assignee: "claude"
epic: "code-walkthrough"
dueDate: null
created: "2026-12-03T11:01:37.000Z"
modified: "2026-12-03T11:10:42.000Z"
completedAt: "2026-12-03T11:10:42.000Z"
labels: ["v0.2.0", "m1", "tools", "core"]
order: "ab"
---
# CWT: Python-module tools/lessonmd.py met tests

Gedeelde parser/editor voor lesson.md: YAML-subset (parse + dump), stappen/tracks/explainer, bewerkingen (frontmatter-sleutel zetten, stapblok herschrijven, ondertitels vervangen, sectie toevoegen). CLI: `python3 tools/lessonmd.py <lesson.md>` print JSON.

Acceptatie:
- AC1: `tools/test_lessonmd.py` (unittest, stdlib): YAML round-trip, foutmeldingen met regelnummer, edits.
- AC2: dump→parse is identiek voor alle huidige lesson.json/step.json-waarden.

Status: eerste versie geschreven tijdens verkenning, nog niet getest.

## Result
- `tools/lessonmd.py`: YAML subset (parse + dump), lesson parser (steps, step/code/subtitles blocks, explainer per language, `<!-- lang: xx -->`), edits that re-parse after each change (`set_meta`, `set_step_meta`, `set_subtitles`, `append_to_step`, `append_step`), `to_json()`, CLI.
- `tools/test_lessonmd.py`: 13 tests, `python3 -m unittest discover -s tools -p 'test_*.py'` → OK (1 skipped: the studio copy does not exist yet, card cwt-studio-md).
- AC2: dump→parse of all 76 current lesson.json/step.json files (without `steps`/`files`) gives identical values.
- Fixed during testing: YAML errors in step blocks now give the line in lesson.md; `>` gets a clear "only literal block scalars" error; `|+` added one newline too many; tab errors have a line number, and tabs inside `|` blocks are allowed.
- Not yet verified: `RepoTest.test_every_lesson_parses` only means something after conversion (cwt-convert-lessons).
