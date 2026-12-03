---
id: "cwt-lesson-md-brief-2026-12-03"
status: "done"
priority: "high"
assignee: "claude"
epic: "code-walkthrough"
dueDate: null
created: "2026-12-03T11:01:37.000Z"
modified: "2026-12-03T11:08:31.000Z"
completedAt: "2026-12-03T11:08:31.000Z"
labels: ["v0.2.0", "m1", "planning", "docs"]
order: "aa"
---
# CWT: Formaat lesson.md vastleggen

Schrijf `docs/briefs/lesson-md.md`: het volledige formaat (frontmatter-sleutels, stapblokken, YAML-subset, meertaligheid, audio-paden relatief aan de .md, foutmeldingen) met één voorbeeld per lestype. Alle andere kaarten verwijzen hiernaar.

Format (zie kaart cwt-lesson-md-brief): één `lessons/<id>/lesson.md` per les. YAML-frontmatter = lesinstellingen (+ `audio: audio/{step}.mp3`-patroon); `# <stap-id>` start een stap; fences ```` ```yaml step ````, ```` ```<taal> code ````, ```` ```vtt subtitles [lang] ````; overige tekst = explainer; `<!-- lang: en -->` wisselt taal in meertalige lessen. Audio blijft apart in `audio/`, relatief aan de .md. Oud mapformaat verdwijnt volledig (keuze gebruiker 2026-12-03).

Acceptatie:
- AC1: elk veld uit oude lesson.json/step.json heeft een plaats of is bewust geschrapt (`files`, `stepsDir`, `steps`).
- AC2: brief goedgekeurd door gebruiker vóór de overige kaarten starten.

## Result
Brief written: `code-walkthrough/docs/briefs/lesson-md.md`. It covers location, structure, lesson and step settings (old→new mapping), multiple languages, the YAML subset, errors, what each tool writes, conversion and scope.
Three decisions are open for the user at the end of the brief (step heading = id only; `lessons/<id>/lesson.md` + `audio/`; code file names dropped).
Not verified: nothing is implemented against it yet.
Approved by the user on 2026-12-03, including the three open decisions.
