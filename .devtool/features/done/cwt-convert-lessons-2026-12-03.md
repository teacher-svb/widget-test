---
id: "cwt-convert-lessons-2026-12-03"
status: "done"
priority: "high"
assignee: "claude"
epic: "code-walkthrough"
dueDate: null
created: "2026-12-03T11:01:37.000Z"
modified: "2026-12-03T11:13:18.000Z"
completedAt: "2026-12-03T11:13:18.000Z"
labels: ["v0.2.0", "m1", "tools", "lessons", "refactor"]
order: "ac"
---
# CWT: Conversiescript en migratie van de 5 lessen

`tools/convert-lesson.py <lesmap>`: oud mapformaat → `lesson.md` + `audio/<stap>[.<lang>].mp3`. Draai op clicker-button, unity-spinner, csharp-to-js-basics, csharp-to-cpp-opfrissen, js-arrays en verwijder de oude stapmappen (git mv voor audio).

Acceptatie:
- AC1: per les en stap gelijke code, cues, explainer (per taal), stapmeta en audio (zelfde bytes).
- AC2: `lessons/index.json` blijft kloppen.

## Result
- `tools/convert-lesson.py <lesson folder> [--keep]`: writes lesson.md, moves the audio to `audio/<step>[.<lang>].mp3`, removes steps/ and lesson.json. Before anything is removed it reads lesson.md back and compares step order, lesson and step settings, code (normalized as the player does), cue timings and texts, and explainers per language. Stops on a level-1 heading in an explainer.
- All 5 lessons converted: clicker-button 4 steps, csharp-to-cpp-opfrissen 35, csharp-to-js-basics 27 (nl + en), js-arrays 2, unity-spinner 3. Self-check passed for all.
- AC1: 98/98 audio files byte-identical to git HEAD. Every lesson has an `audio:` pattern in its front matter.
- AC2: `lessons/index.json` unchanged; ids match the folders.
- Bug found and fixed: the git check used a relative path in the wrong folder, so in the real repo the files were moved and deleted without git (unstaged ` D` + `??`). Content is correct; `git add -A` will show them as renames. After the fix it was tested in a scratch repo: real `R` renames.
- Not verified yet: player behaviour (equivalence old vs new loader is in cwt-player-load-md). `code-walkthrough.zip` in the root still contains the old format; not touched.
