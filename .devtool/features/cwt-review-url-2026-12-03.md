---
id: "cwt-review-url-2026-12-03"
status: "review"
priority: "high"
assignee: "claude"
epic: "code-walkthrough"
dueDate: null
created: "2026-12-03T13:54:49.000Z"
modified: "2026-12-03T14:10:20.000Z"
completedAt: null
labels: ["v0.3.0", "m2", "review"]
order: "b3"
---
# CWT: Review: lessen via URL

Independent review (stern-reviewer), then the user: publish the integration (npx gitbook integration publish) and try a block with a raw URL in GitBook. The user moves this card to done.

## Result
Independent review (stern-reviewer) of e375457: APPROVE, 2 minor findings, 3 unverified suspicions.

Fixed:
1. Every raw `.md` link (README.md, CHANGELOG.md) unfurled into a block. Now unfurl fetches the file and only accepts it if it has front matter or a `# <step-id>` heading; otherwise the link stays a link. A 404 also stays a link.
2. authoring-lessons.md promised that any pasted lesson.md link becomes the block; it now says `raw.githubusercontent.com`, and that other hosts must be added to `urlUnfurl`.
3. (suspicion) `url.change` threw when the state had no `url`: guarded.
4. (suspicion) A folder URL (`.../lessons/x/`) worked in the player but showed "Could not load" in the block: the block now appends `lesson.md`, as the player does.

Not fixed, to check in GitBook:
- When unfurl returns nothing for a non-lesson raw link (`.py`, `.json`, README.md), GitBook should keep it as a plain link. The typings don't say this for sure. Test: paste a raw README.md link into a page with `gitbook integration dev` or after publishing.

Checks after the fixes: typecheck OK. The stub test passes: all earlier scenarios unchanged, plus README.md → link, missing lesson.md → link, folder URL → `.../lesson.md`, state without url → `{lesson}` kept.

For the user: publish (`npx gitbook integration check` / `publish`), test a block with a raw lesson.md URL, an older block, and pasting a raw README.md link, then move this card to done.
