---
id: "cwt-docs-md-2026-12-03"
status: "done"
priority: "medium"
assignee: "claude"
epic: "code-walkthrough"
dueDate: null
created: "2026-12-03T11:01:37.000Z"
modified: "2026-12-03T11:28:24.000Z"
completedAt: "2026-12-03T11:28:24.000Z"
labels: ["v0.2.0", "m1", "docs"]
order: "aj"
---
# CWT: README's bijwerken

code-walkthrough/README.md (mappenstructuur, lesson.json/step.json-secties → lesson.md, tools, embedding), narration-stack/README.md + compose.yaml-commentaar, gitbook-integration/README.md, kop van player.js.

Acceptatie: geen verwijzingen meer naar lesson.json/step.json/explainer.md behalve in de conversiesectie.

## Result
- code-walkthrough/README.md: intro, folder structure, "How a step works", new "lesson.md" section (example, rules, YAML subset, lesson and step settings tables replacing lesson.json/step.json), morph example in YAML, subtitles, narrate steps, narration override in front matter, multiple languages (`<!-- lang -->`), adding a language/step/lesson, conversion from the old format, checks, embedding (`mount` URL, `embed.html?lesson`). Old file names only remain in the conversion section and the whisper example.
- narration-stack/README.md "Save to a lesson" and compose.yaml comment; studio toast text "Saved the audio and subtitles to …".
- gitbook-integration/README.md (done in cwt-gitbook-md); player.js header comment (cwt-player-load-md).
- Final checks: Python 14 tests OK, parser parity 33/33, `node --check` on the JS files, `py_compile` on tools and studio, GitBook typecheck OK.
- Found: `tools/__pycache__` is tracked in git → backlog card cwt-idea-untrack-pycache.
