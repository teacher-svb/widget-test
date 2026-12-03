---
id: "cwt-idea-untrack-pycache-2026-12-03"
status: "backlog"
priority: "low"
assignee: "claude"
epic: "code-walkthrough"
dueDate: null
created: "2026-12-03T11:28:24.000Z"
modified: "2026-12-03T11:28:24.000Z"
completedAt: null
labels: ["v0.3.0", "tools", "idea"]
order: "an"
---
# CWT: tools/__pycache__ uit git halen

`code-walkthrough/tools/__pycache__/*.pyc` is committed, so every tool run shows modified files. Proposal: `git rm -r --cached code-walkthrough/tools/__pycache__` and add `__pycache__/` to `code-walkthrough/.gitignore`. Found during cwt-docs-md.
