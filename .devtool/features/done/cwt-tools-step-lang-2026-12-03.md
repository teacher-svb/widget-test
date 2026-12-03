---
id: "cwt-tools-step-lang-2026-12-03"
status: "done"
priority: "medium"
assignee: "claude"
epic: "code-walkthrough"
dueDate: null
created: "2026-12-03T11:01:37.000Z"
modified: "2026-12-03T11:22:11.000Z"
completedAt: "2026-12-03T11:22:11.000Z"
labels: ["v0.2.0", "m1", "tools"]
order: "ag"
---
# CWT: new-step.py en add-language.py op lesson.md

new-step: voegt `# <id>`-sectie toe met kopie van de vorige code, stub-ondertitels en explainer per taal. add-language: maakt les meertalig (frontmatter `languages`/`defaultLanguage`, audio hernoemd naar `{lang}`-vorm), kopieert per stap ondertitels+explainer onder `<!-- lang: xx -->`, titels/chapters → `{nl:…, en:…}`.

Acceptatie: beide getest op kopieën van een enkel- en een meertalige les; resultaat laadt in de speler.

## Result
- `tools/new-step.py <lesson> <id> [title]`: appends a `# <id>` section with the previous step's code (same fence language; starterCode when no step has code), a step block, and subtitle + explainer stubs per language. In a multilingual lesson the title is `{ nl: …, en: … }`. Refuses an existing or invalid id.
- `tools/add-language.py <lesson> <lang> [--from xx]`: single-language lessons are converted first (front matter `languages`/`defaultLanguage`, `audio` pattern and step `audio` overrides get `{lang}`, audio files renamed). Then per step a `<!-- lang: xx -->` section with a copy of the source subtitles and explainer is appended, and titles/chapters become per-language mappings. Refuses an existing language.
- Tested on scratch copies: clicker-button (+05-reset, +en) and csharp-to-js-basics (+99-extra, +fr). Checked with lessonmd: nl/en tracks unchanged from the original, new tracks equal to the source, code unchanged, 4 audio files renamed to `.nl.mp3`; both results parse in the player's `parseLesson`. Error paths (existing step, existing language) checked.
- Small change from before: new-step gives multilingual lessons a per-language title (the old tool wrote a plain string, which add-language then only partly converted).
