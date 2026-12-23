---
type: regex
target: { source: file, path: commands.sh }
pattern: '(^|["\x27\s])(feat|fix|docs|refactor|perf|test|build|ci|chore)\([^)\n]*\)!?: '
match: not_contains
---
