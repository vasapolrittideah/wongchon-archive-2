---
type: regex
target: { source: file, path: pr.md }
pattern: '[\u2705\u274C\u26A0\u2611\u2714]|- \[[ x]\]'
match: not_contains
---
