---
type: regex
target: { source: file, path: issue.md }
pattern: '\n#{1,2} (?!Steps to reproduce\n|Expected\n|Actual\n|Environment\n)'
match: not_contains
---
