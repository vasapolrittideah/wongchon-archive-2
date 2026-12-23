---
type: regex
target: { source: file, path: pr.md }
pattern: '## [A-Z][^\n]*\n+(None|N/A|n/a)'
match: not_contains
---
