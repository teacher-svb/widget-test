---
id: "cwt-pages-embed-2026-12-03"
status: "done"
priority: "medium"
assignee: "claude"
epic: "code-walkthrough"
dueDate: null
created: "2026-12-03T11:01:37.000Z"
modified: "2026-12-03T11:18:05.000Z"
completedAt: "2026-12-03T11:18:05.000Z"
labels: ["v0.2.0", "m1", "player", "pages"]
order: "ae"
---
# CWT: index.html en embed.html naar lesson.md

`index.html` en `embed.html` mounten `lessons/<id>/lesson.md`. Parameters blijven gelijk. (Een `?src=<url>` voor extern gehoste lessen is een aparte idee-kaart.)

Acceptatie: alle lessen laden via beide pagina's.

## Result
- `index.html` and `embed.html` mount `lessons/<id>/lesson.md`; embed.html's comment says so. Parameters unchanged.
- Checked in headless Chromium (Playwright's chrome-headless-shell, `--dump-dom`, served with `python3 -m http.server`): all 5 lessons load through both pages, with step list, first step title, rendered explainer and source `lessons/<id>/lesson.md#<step>`. A lesson.md with a YAML error shows "lessons/…/lesson.md, line 6: expected ',' or ']' …" without the "serve over HTTP" hint; a missing lesson shows the HTTP 404 with the hint.
- Not verified: playback itself (play, typing, audio, CodeMirror from the CDN) in a real browser — review card.
