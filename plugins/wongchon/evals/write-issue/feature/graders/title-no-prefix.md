---
type: regex
target: { source: file, path: issue.md }
pattern: '^(# )?(Title: )?`?(\[|(feat|feature|fix|bug|task|chore|docs)(\([^)]*\))?!?: )'
flags: i
match: not_contains
---
