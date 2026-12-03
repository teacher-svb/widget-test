---
id: "cwt-docs-url-2026-12-03"
status: "done"
priority: "medium"
assignee: "claude"
epic: "code-walkthrough"
dueDate: null
created: "2026-12-03T13:54:49.000Z"
modified: "2026-12-03T14:05:18.000Z"
completedAt: "2026-12-03T14:05:18.000Z"
labels: ["v0.3.0", "m2", "docs"]
order: "b2"
---
# CWT: Documentatie voor lessen via URL

code-walkthrough/README.md (embed.html table), docs/authoring-lessons.md section 10, gitbook-integration/README.md (block, urlUnfurl, no lessons/index.json needed).

## Result
- `code-walkthrough/README.md`: `src` row in the embed.html table plus an iframe example with an encoded raw URL; the GitBook paragraph mentions the URL field.
- `docs/authoring-lessons.md` section 10: the "planned, not available yet" line is replaced by `embed.html?src=` (CORS note) and a GitBook bullet.
- `gitbook-integration/README.md`: diagram, hosting (lessons may live elsewhere; `lessons/index.json` no longer needed for the block), urlUnfurl for raw, usage with **Show lesson**, how older blocks behave, "How it fits together" table, URL rule, limits (lessons must be public).
- Checked that the security sentence holds: explainer Markdown is escaped before inline formatting, links only allow http(s)/#/relative, and the preview iframe has `sandbox="allow-scripts allow-modals"`.
