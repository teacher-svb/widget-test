---
id: "cwt-idea-check-lesson-2026-12-03"
status: "backlog"
priority: "low"
assignee: "claude"
epic: "code-walkthrough"
dueDate: null
created: "2026-12-03T13:30:47.000Z"
modified: "2026-12-03T13:30:47.000Z"
completedAt: null
labels: ["v0.3.0", "tools", "idea"]
order: "ao"
---
# CWT: check-lesson: inhoudelijke controles op een lesson.md

`lessonmd.py` checks the format only. The authoring guide (section 5) asks authors to check by hand: typing cue numbers within the number of cues, audio files that exist, overlapping or decreasing cue times, steps without title, steps without subtitles and without duration. A `tools/check-lesson.py` (warnings + exit code) would make this usable in other projects' CI and for checking AI-generated lessons.
