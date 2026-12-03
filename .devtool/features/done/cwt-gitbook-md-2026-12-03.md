---
id: "cwt-gitbook-md-2026-12-03"
status: "done"
priority: "low"
assignee: "claude"
epic: "code-walkthrough"
dueDate: null
created: "2026-12-03T11:01:37.000Z"
modified: "2026-12-03T11:24:41.000Z"
completedAt: "2026-12-03T11:24:41.000Z"
labels: ["v0.2.0", "m1", "gitbook-integration"]
order: "ai"
---
# CWT: GitBook-integratie leest talen uit lesson.md

`gitbook-integration/src/index.tsx` `loadLanguages`: frontmatter van `lessons/<id>/lesson.md` i.p.v. `lesson.json` (`languages: [..]` of blokvorm).

Acceptatie: `npm run typecheck` slaagt; README bijgewerkt.

## Result
- `gitbook-integration/src/index.tsx`: `loadLanguages` fetches `lessons/<id>/lesson.md` and reads `languages` from the front matter with a small `frontMatterLanguages` (flow `[nl, en]` or a `- nl` list; only that key, the player has the full parser). README table row updated.
- `npm run typecheck` OK. The function, transpiled and run on all 5 lessons: [] / ["nl"] / ["nl","en"] as expected; block list with quotes and comment → ["nl","en"]; no front matter or unclosed front matter → [].
- Not verified: `gitbook integration check`/publish and the block in GitBook itself (needs a GitBook account and a public player URL).
