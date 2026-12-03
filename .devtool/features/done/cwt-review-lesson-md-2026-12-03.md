---
id: "cwt-review-lesson-md-2026-12-03"
status: "done"
priority: "high"
assignee: "claude"
epic: "code-walkthrough"
dueDate: null
created: "2026-12-03T11:01:37.000Z"
modified: "2026-12-03T13:49:15.342Z"
completedAt: "2026-12-03T13:49:15.342Z"
labels: ["v0.2.0", "m1", "review"]
order: "aZ"
---
# CWT: Review: lesson.md-formaat

Handmatige controle door gebruiker: lessen afspelen in de browser (typen, morph, audio, ondertitels, taalwissel, explainer), narrate/studio in de echte omgeving. Daarvoor onafhankelijke review (stern-reviewer).

Acceptatie: gebruiker zet deze kaart op done.

## Notes
- 2026-12-03: independent review (stern-reviewer) started, then stopped at the user's request before it reported anything. Restart it on resume.
- 2026-12-03: second stern review completed: CHANGES REQUESTED, 2 major + 5 minor, all reproduced by the reviewer. Each one checked and fixed:
  1. MAJOR `audio: null` on a step made narrate.py and the studio invent `audio/{step}.mp3` and overwrite the lesson's audio pattern. Fixed with one shared `Lesson.audio_target()`; narrate skips such steps ("audio: null, skipped"), the studio refuses with a clear message; the pattern is only added when neither lesson nor step has one. Reproduced scenario now: `media/01-a.mp3` written, 02-b skipped, front matter unchanged.
  2. MAJOR UTF-8 BOM: Python did not see the front matter (the player did). Both parsers now drop a leading BOM; tests on both sides.
  3. minor: duplicate-key error gave the line within the YAML; now the line in lesson.md (as in the player).
  4. minor: `set_meta` left `- item` lines at the key's indentation behind; fixed (add-language on `languages:\n- nl` works).
  5. minor: dump_yaml wrote keys with `[ ] { } ,` unquoted, and `|` blocks lost whitespace-only lines; keys are now quoted like flow keys, and such strings are written as quoted strings. convert-lesson with lexicon `int[]` / `List<int, string>` and an indented blank line in starterCode works.
  6. minor: convert-lesson's level-1 heading check also matched `# comment` inside fenced code; now skips fences.
  7. minor: an unclosed fence silently swallowed the rest of the file; now an error ("the fenced block is not closed") in both parsers.
  - Pre-existing, fixed because the format invites it: the explainer renderer now handles ```` ```` ```` and ~~~ fences (closing fence of the same character and at least the same length). Equivalence with the old loader is still identical for all 5 lessons, so existing explainers render the same.
  - Pre-existing, not fixed: the studio joins multi-line cues into one line when it saves (core.parse_vtt). No lesson has multi-line cues.
- After the fixes: Python 20 tests OK, parser parity 39/39, old-vs-new loader identical for 5 lessons, narrate dry-run identical to the old tool for 5 lessons. The reviewer cleared the earlier scratch scripts; they were recreated for this run.
- Remaining for the user (this card): play the lessons in a real browser (typing, morph, audio, subtitles, language switch, explainer), and if possible narrate.py / Narration Studio with a real engine. Then move this card to done.- 2026-12-03: the user tested in the browser ("ziet er allemaal goed uit") and approved pushing.
