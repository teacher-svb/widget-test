---
id: "cwt-gitbook-url-2026-12-03"
status: "done"
priority: "high"
assignee: "claude"
epic: "code-walkthrough"
dueDate: null
created: "2026-12-03T13:54:49.000Z"
modified: "2026-12-03T14:03:06.000Z"
completedAt: "2026-12-03T14:03:06.000Z"
labels: ["v0.3.0", "m2", "gitbook-integration"]
order: "b1"
---
# CWT: GitBook-blok met een URL-veld in plaats van de lessenkiezer

Decided with the user on 2026-12-03: only a URL field (no lesson picker).

- Block props: `url` (a lesson.md) and `language`. Old blocks with `lesson` keep working: their URL is `<Player URL>lessons/<id>/lesson.md`.
- Editors get a text field for the URL and the audio-language select, filled from the lesson's front matter.
- The webframe loads `embed.html?src=<url>`.
- Pasting a raw.githubusercontent.com link to a lesson.md turns into the block (urlUnfurl), next to the existing player links.

Acceptance: `npm run typecheck`; the URL logic tested outside GitBook. Publishing and trying it in GitBook is for the user (needs their API token).

## Result
- `gitbook-integration/src/index.tsx`: props `url` (https lesson.md) + `language`; old blocks with `lesson` keep working (their webframe still uses `embed.html?lesson=<id>`, editors see `<Player URL>lessons/<id>/lesson.md` in the field). Editors get a "Lesson URL" text input with a **Show lesson** button (ContentKit `textinput` has no change event) and the Audio select when the lesson has 2+ languages (from its front matter). Messages for: no URL yet, a non-https URL (the block keeps showing the previous lesson), and a URL that cannot be loaded (address or CORS). The webframe loads `embed.html?src=<url>`. The lesson list (`lessons/index.json`) is no longer used by the block.
- Paste handling (`@link.unfurl`): an https link ending in `.md` → `{url}`; `embed.html?src=<url>&lang=` → `{url, language}`; `embed.html?lesson=` / `index.html#id` → `{lesson}` as before; other links stay links. `gitbook-manifest.yaml` `urlUnfurl` adds `https://raw.githubusercontent.com/**`.
- Checks: `npm run typecheck` OK. The block bundled with esbuild (runtime stubbed, GitBook's real ContentKit JSX factory) and driven with fake elements and context: 8 render/action scenarios and 6 pasted links, output as listed above.
- Not verified: in GitBook itself. Publishing needs the user's API token (`npx gitbook integration publish`); then add a block, paste a raw lesson.md link, and check an older block still plays.
