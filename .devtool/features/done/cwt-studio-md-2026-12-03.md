---
id: "cwt-studio-md-2026-12-03"
status: "done"
priority: "medium"
assignee: "claude"
epic: "code-walkthrough"
dueDate: null
created: "2026-12-03T11:01:37.000Z"
modified: "2026-12-03T11:24:07.000Z"
completedAt: "2026-12-03T11:24:07.000Z"
labels: ["v0.2.0", "m1", "narration-stack", "narration"]
order: "ah"
---
# CWT: Narration Studio op lesson.md

`server.py`: lessen vinden via `**/lesson.md`, cues lezen uit de fence, opslaan schrijft audio + timings terug in de .md. Kopie van `lessonmd.py` in `studio/app/` (stack wordt als losse zip uitgerold); test faalt als de kopie afwijkt. Neemt de standaardtaal van meertalige lessen (oude code ondersteunde `{lang}` daar niet).

Acceptatie: lijst/laden/opslaan getest tegen een tijdelijke lessenmap zonder TTS-engine.

## Result
- `narration-stack/studio/app/server.py`: finds lessons via `**/lesson.md` (max 4 levels, hidden folders skipped), reads the step's cues from its subtitles block, and "Save to lesson" writes the audio to the lesson's `audio` pattern (adds `audio: audio/{step}.mp3` to the front matter when missing), the timings into the subtitles block (markup kept), and sets the owner of the audio, its folder and lesson.md. The audio path is checked to stay inside the lesson folder. Response `path` is `<lesson>/lesson.md#<step>`. compose.yaml comment updated.
- Works in the lesson's default language. That fixes an old bug: multilingual lessons used to look for a literal `subtitles.{lang}.vtt`. Titles that are `{ nl: …, en: … }` are now shown in the default language instead of "[object Object]".
- `studio/app/lessonmd.py` is a copy of `tools/lessonmd.py`; `test_studio_copy_is_identical` is now required (was a skip).
- `Lesson.set_subtitles` can now add a missing subtitles block (after the step/code blocks for the default language, in a `<!-- lang -->` section otherwise), with a test.
- Tested by importing server.py with a temporary DATA_DIR/LESSONS_DIR and fake finished jobs: list (nested lesson id `course/js-arrays`, hasAudio), lesson-step text, save into a lesson without an audio pattern and into a multilingual lesson (only the nl block changed), and refusal of `../x` and an unknown step. Tests: 14 Python OK, parser parity 33/33.
- Not verified: the Docker image build and the studio UI.
