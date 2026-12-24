---
type: regex
target: { source: file, path: issue.md }
pattern: '\n#{1,2} (?!Why\n|Done when\n|Out of scope\n)'
match: not_contains
---
