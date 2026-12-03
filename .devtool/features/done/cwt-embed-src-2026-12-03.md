---
id: "cwt-embed-src-2026-12-03"
status: "done"
priority: "high"
assignee: "claude"
epic: "code-walkthrough"
dueDate: null
created: "2026-12-03T13:54:49.000Z"
modified: "2026-12-03T14:00:51.000Z"
completedAt: "2026-12-03T14:00:51.000Z"
labels: ["v0.3.0", "m2", "pages"]
order: "b0"
---
# CWT: embed.html?src=<url> laadt een lesson.md van elke https-URL

Decided with the user on 2026-12-03: any https URL is allowed (not an allowlist); the source URL is shown under the explainer; code of a lesson only runs in the sandboxed preview.

- `embed.html?src=<https URL of a lesson.md>`; `?lesson=<id>` keeps working. Refuse other schemes (http:, javascript:, data:, relative paths) with a clear message.
- Audio paths stay relative to the lesson.md URL.

Acceptance: a lesson from raw.githubusercontent.com (main) plays in embed.html, audio included; invalid src values are refused; ?lesson=<id> unchanged.

## Result
- `embed.html?src=<url>`: plays the lesson.md at that URL. https only (http only for localhost/127.0.0.1/[::1], for testing). Anything else (http to another host, `javascript:`, relative paths, no URL) shows "This lesson URL cannot be used". `?lesson=<id>` unchanged; the "no lesson" message mentions `?src=`.
- raw.githubusercontent.com checked: `Access-Control-Allow-Origin: *`, lesson.md as text/plain, mp3 as audio/mpeg, cache max-age 300 (changes show up within 5 minutes).
- Tested in headless Chromium through the DevTools protocol (real time; `--virtual-time-budget` fires loadAudio's 10 s fallback too early, so audio looked missing in that mode, also for local lessons): `embed.html?src=<raw main>/clicker-button/lesson.md` loads all 4 steps with audio from `…/clicker-button/audio/*.mp3`; `csharp-to-js-basics` with `&lang=en` loads the `.en.mp3` files. A 404 URL shows the HTTP error. `?lesson=js-arrays` and the localhost http case work.
- Player: the "serve the folder over HTTP" hint now only appears when the page was opened from disk (`file:`), not for a 404 on another host.
